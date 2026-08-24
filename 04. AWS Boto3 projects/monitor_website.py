import requests
import smtplib
import os
import paramiko
import boto3
import time
import schedule
import socket

EMAIL_ADDRESS=os.environ.get('EMAIL_ADDR')
EMAIL_PASSWORD=os.environ.get('EMAIL_PASS')
ec2_client=boto3.client('ec2', region_name='eu-west-3')
instance_id='i-0b28dc4c77ed43d66'

def request():
    response=requests.get('http://ec2-13-38-118-189.eu-west-3.compute.amazonaws.com:8080/')
    return response

# def check_instance_status():
#     statuses = ec2_client.describe_instance_status(
#         IncludeAllInstances=True
#     )
#     for status in statuses['InstanceStatuses']:
#         return status

def restart_server_and_container():
    # restart AWS Server
    print('Rebooting the server...')
    ec2_client.reboot_instances(
        InstanceIds=[instance_id]
    )

    # restart the application
    try:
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

        # Wait until instance is up and status is OK
        print("Waiting for instance to become running and pass status checks...")

        # (instance_status_ok) is a predefined waiter that waits until:
        # The instance is in the 'running' state and has passed both system and instance status checks.
        waiter = ec2_client.get_waiter('instance_running')
        # This line will pause the script until this EC2 instance is:
        # Running and Healthy (as determined by AWS status checks)
        waiter.wait(InstanceIds=[instance_id])
        print("Instance is now running")
        time.sleep(10)
        restart_container()
        if request().status_code == 200:
            msg = "Successfully restored the application ..."
            send_notification(msg)
    except Exception as e:
        print(f"Error: {e}")

def restart_container():
    print('Restarting the Application ...')
    # restart the application
    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(hostname='13.38.118.189', username='ec2-user', key_filename='/Users/Totti/.ssh/pod-server.pem', timeout=30)
        stdin, stdout, stderr = ssh.exec_command('sudo service docker start && sleep 5 && docker start 86243d38b3a8')
        print(stdout.readlines())
        ssh.close()
    except socket.timeout:
        print("SSH command timed out.")


def send_notification(email_msg):
    print('Sending an email...')
    with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
        smtp.starttls()
        smtp.ehlo()
        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        message = f"Subject: SITE DOWN\n{email_msg}"
        smtp.sendmail(EMAIL_ADDRESS, EMAIL_ADDRESS, message)


def monitor_app():
    try:
        if request().status_code == 200:
            print('Application is running successfully!')
        else:
            print('Application Down. Fix it!')
            msg = f'Application returned {request().status_code}'
            send_notification(msg)
            restart_container()
    except Exception as ex:
        print(f'Connection error happened: {ex}')
        msg = 'Application not accessible at all'
        send_notification(msg)
        restart_server_and_container()

schedule.every(25).seconds.do(monitor_app)
while True:
    schedule.run_pending()


