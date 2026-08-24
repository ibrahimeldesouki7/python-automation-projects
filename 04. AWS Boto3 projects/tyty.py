import time
import boto3
import requests
import smtplib
import os
import paramiko
import schedule
import socket

ec2_client = boto3.client('ec2', region_name='eu-central-1')
EMAIL_ADDRESS = os.environ.get('EMAIL_ADDR')
EMAIL_PASSWORD = os.environ.get('EMAIL_PASS')

def request():
    response = requests.get('http://ec2-35-159-82-139.eu-central-1.compute.amazonaws.com:8080')
    return response

def send_notification(email_msg):
    # send email to me
    with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
        smtp.starttls()
        smtp.ehlo()
        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        message = f"Subject: SITE DOWN\n{email_msg}"
        smtp.sendmail(EMAIL_ADDRESS, EMAIL_ADDRESS, message)

def restart_container():
    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(hostname='35.159.82.139', username='admin', key_filename='C:\\Users\\Totti\\.ssh\\frank-ssh-key.pem')
        stdin, stdout, stderr = ssh.exec_command('sudo service docker start && sleep 5 && docker start 3fdfe532e2e8')
        print(stdout.readlines())
        ssh.close()
        print('Application restarted')
    except Exception as e:
        print(f"[ERROR] Failed to SSH and restart container: {e}")
        send_notification(f"Container restart failed: {e}")


def restart_server_and_container():
    try:
        # restart EC2 instance(server)
        print('rebooting the EC2 instance...')
        instances = ec2_client.describe_instances(
            Filters=[
                {
                    'Name': 'tag:Name',
                    'Values': ['production']
                }
            ]
        )
        # print(Reservations)
        reservations = instances['Reservations']
        instance_id = None
        for reservation in reservations:
            # print(reservation)
            instance = reservation['Instances']
            for ins in instance:
                # print(ins)
                instance_id = ins['InstanceId']
                # print(instance_id)
                instance_state = ins['State']['Name']

        ec2_client.reboot_instances(
            InstanceIds=[instance_id]
        )


        # Restart the Application

        # while True:
        #     response = ec2_client.describe_instances(
        #       InstanceIds=[instance_id]
        #     )
        #     state = response['Reservations'][0]['Instances'][0]['State']['Name']
        #     if state == 'running':
        #         time.sleep(5)
        #         restart_container()
        #         break
        #     else:
        #         time.sleep(5)

        #           OR

        # Wait until [instance is up] and [status is OK]
        print("Waiting for instance to become running and pass status checks...")

        waiter = ec2_client.get_waiter('instance_status_ok')
        # (instance_status_ok) is a predefined waiter that waits until:
        # The instance is in the 'running' state, and it has passed both system and instance status checks.
        waiter.wait(InstanceIds=[instance_id])
        # This line will pause the script until this EC2 instance is:
        # Running and Healthy (as determined by AWS status checks)
        print("Instance is ready.")

        # Waits until the EC2 instance is ready to accept SSH connections (on port 22), before trying to connect via SSH
        def wait_for_ssh(hostname, port=22, timeout=300):
            print(f"Waiting for SSH to become available on {hostname}...")

            # Records the start time so we can track how long we've been waiting
            start_time = time.time()
            # while loop runs as long as the time is not exceeded over timeout (300 sec)
            while time.time() - start_time < timeout:
                try:
                    with socket.create_connection((hostname, port), timeout=5):
                        print("SSH is now available!")
                        return True
                except (socket.timeout, ConnectionRefusedError, OSError):
                    time.sleep(5)
            raise TimeoutError(f"SSH not available on {hostname}:{port} after {timeout} seconds.")

            # “Keep trying to connect to SSH every 5 seconds, for up to 5 minutes
            # If we connect successfully, return True
            # If connection fails (ex: SSH not up yet), catch the error [except:] and Wait 5 seconds and try again
            # This continues until either: Connection succeeds, or Timeout is reached [raise TimeoutError]


        # Then call this before SSH connection
        wait_for_ssh('35.159.82.139')
        restart_container()

        def wait_for_app(url, timeout=300):
            print(f"Waiting for application to become available at {url}...")
            start_time = time.time()
            while time.time() - start_time < timeout:
                try:
                    response = requests.get(url, timeout=5)
                    if response.status_code == 200:
                        print("Application is up and running!")
                        return True
                except (requests.ConnectionError, requests.Timeout):
                    pass
                time.sleep(5)
            raise TimeoutError(f"Application not available at {url} after {timeout} seconds.")

        wait_for_app('http://ec2-35-159-82-139.eu-central-1.compute.amazonaws.com:8080')
        msg = "Successfully restored the application ..."
        send_notification(msg)

    except Exception as e:
        print(f"Error: {e}")


def monitor_application():
    try:
        if request().status_code == 200:
            print('Application is running successfully!')
        else:
            print('Application Down. Fix it!')
            msg = f'Application returned {request().status_code}'
            send_notification(msg)
            # Restart the Application
            restart_container()
    except Exception as ex:
        print(f'Connection error happened: {ex}')
        msg = f'Application not accessible at all'
        send_notification(msg)
        # restart EC2 instance(server)
        restart_server_and_container()

schedule.every(3).minutes.do(monitor_application)
while True:
    schedule.run_pending()
    time.sleep(1)