from operator import itemgetter

import boto3
import schedule

import time
import threading
import keyboard  # Non-blocking keyboard listener

# ec2_client = boto3.client('ec2')
# all_available_vpcs = ec2_client.describe_vpcs()
# # print(all_available_vpcs["Vpcs"])
#
# vpcs = all_available_vpcs["Vpcs"]
# for vpc in vpcs:
#     print(vpc["VpcId"])
#     # print(vpc["CidrBlockAssociationSet"])
#     cidr_block_assoc_sets = vpc["CidrBlockAssociationSet"]
#     for assoc_set in cidr_block_assoc_sets:
#         print(assoc_set["CidrBlockState"])

"""
ec2_client = boto3.client('ec2', region_name = "eu-central-1")
ec2_resource = boto3.resource('ec2', region_name = "eu-central-1")


# new_vpc = ec2_resource.create_vpc(
#     CidrBlock="10.0.0.0/16"
# )
#
# new_vpc.create_subnet(
#     CidrBlock="10.0.1.0/24"
# )
#
# new_vpc.create_subnet(
#     CidrBlock="10.0.2.0/24"
# )
#
# new_vpc.create_tags(
#     Tags=[
#         {
#             'Key': 'Name',
#             'Value': 'my-vpc'
#         },
#     ]
# )
#
# all_available_vpcs = ec2_client.describe_vpcs()
# # print(all_available_vpcs["Vpcs"])
#
# vpcs = all_available_vpcs["Vpcs"]
# for vpc in vpcs:
#     print(vpc["VpcId"])
#     # print(vpc["CidrBlockAssociationSet"])
#     cidr_block_assoc_sets = vpc["CidrBlockAssociationSet"]
#     for assoc_set in cidr_block_assoc_sets:
#         print(assoc_set["CidrBlockState"])

# reservations = ec2_client.describe_instances()
# for reservation in reservations['Reservations']:
#     instances = reservation['Instances']
#     for instance in instances:
#         print(f"Instance {instance['InstanceId']} is {instance['State']['Name']}")

# Flag to control main loop
keep_running = True

def check_instance_status():
    statuses = ec2_client.describe_instance_status(
        IncludeAllInstances = True
    )
    for status in statuses['InstanceStatuses']:
        ins_state = status['InstanceState']['Name']
        ins_status = status['InstanceStatus']['Status']
        sys_status = status['SystemStatus']['Status']
        # print(f"Instance {status['InstanceId']} status is {ins_status} and system status is {sys_status}")
        print(f"Instance {status['InstanceId']} is {ins_state} with instance status {ins_status} and system status is {sys_status}")
        print("----------------------------")
    print("##############################\n")

# Keyboard listener function
def listen_for_quit():
    global keep_running
    while keep_running:
        if keyboard.is_pressed('q'):
            print("Exiting program... (you pressed 'q')")
            keep_running = False
            break
        time.sleep(0.1)

schedule.every(5).seconds.do(check_instance_status)

# Start the keyboard listener in a separate thread
listener_thread = threading.Thread(target=listen_for_quit, daemon=True)
listener_thread.start()

# Main loop
while keep_running:
    schedule.run_pending()
    time.sleep(1)

print("Program terminated.")
"""

"""
ec2_client_paris = boto3.client('ec2', region_name = "eu-west-3")
ec2_resource_paris = boto3.resource('ec2', region_name = "eu-west-3")

ec2_client_frankfurt = boto3.client('ec2', region_name = "eu-central-1")
ec2_resource_frankfurt = boto3.resource('ec2', region_name = "eu-central-1")

instance_ids_paris = []
instance_ids_frankfurt = []

reservations_paris = ec2_client_paris.describe_instances()["Reservations"]
for res in reservations_paris:
    instances = res['Instances']
    for ins in instances:
        instance_ids_paris.append(ins['InstanceId'])

response = ec2_resource_paris.create_tags(
    Resources=instance_ids_paris,
    Tags=[
        {
            'Key': 'environment',
            'Value': 'prod'
        },
    ]
)


reservations_frankfurt = ec2_client_frankfurt.describe_instances()["Reservations"]
for res in reservations_frankfurt:
    instances = res['Instances']
    for ins in instances:
        instance_ids_frankfurt.append(ins['InstanceId'])

response = ec2_resource_frankfurt.create_tags(
    Resources=instance_ids_frankfurt,
    Tags=[
        {
            'Key': 'environment',
            'Value': 'dev'
        },
    ]
)
"""

"""
client = boto3.client("eks", region_name = "eu-central-1")
clusters = client.list_clusters()['clusters']

def eks_cluster():
    for cluster in clusters:
        response = client.describe_cluster(
            name = cluster
        )
        cluster_info = response['cluster']

        cluster_status = cluster_info['status']
        cluster_endpoint = cluster_info['endpoint']
        cluster_version = cluster_info['version']
        print(f"Cluster {cluster} status is {cluster_status}")
        print(f"Cluster endpoint: {cluster_endpoint}")
        print(f"Cluster version: {cluster_version}")
    print("#######################")

schedule.every(6).seconds.do(eks_cluster)
while True:
    schedule.run_pending()
"""

"""
ec2_client = boto3.client("ec2", region_name = "eu-central-1")
def create_volume_snapshots():
    volumes = ec2_client.describe_volumes(
        Filters=[
            {
                'Name': 'tag:Name',
                'Values': ['prod']
            }
        ]
    )
    for volume in volumes['Volumes']:
        new_snapshot = ec2_client.create_snapshot(
            VolumeId = volume['VolumeId']
        )
        print(new_snapshot)

schedule.every(15).seconds.do(create_volume_snapshots)
while True:
    schedule.run_pending()
"""

"""
from operator import itemgetter
ec2_client = boto3.client("ec2", region_name = "eu-central-1")
def delete_snapshot():
    snapshots = ec2_client.describe_snapshots(
        OwnerIds=['self']
    )

    sorted_by_date = sorted(snapshots['Snapshots'], key = itemgetter('StartTime'), reverse = True)

    for snap in sorted_by_date[2:]:
        response = ec2_client.delete_snapshot(
            SnapshotId = snap['SnapshotId']
        )
        print(response)

schedule.every().day.do(delete_snapshot)
while True:
    schedule.run_pending()
"""

"""
from operator import itemgetter
ec2_client = boto3.client("ec2", region_name = "eu-central-1")
def delete_snapshot():
    volumes = ec2_client.describe_volumes(
        Filters=[
            {
                'Name': 'tag:Name',
                'Values': ['prod']
            }
        ]
    )

    for volume in volumes['Volumes']:
        print(volume['VolumeId'])
        snapshots = ec2_client.describe_snapshots(
            OwnerIds=['self'],
            Filters=[
                {
                    'Name': 'volume-id',
                    'Values': [volume['VolumeId']]
                }
            ]
        )

        sorted_by_date = sorted(snapshots['Snapshots'], key=itemgetter('StartTime'), reverse=True)

        for snap in sorted_by_date[2:]:
            response = ec2_client.delete_snapshot(
                SnapshotId=snap['SnapshotId']
            )
            print(response)

schedule.every().day.do(delete_snapshot)
while True:
    schedule.run_pending()
"""


"""
from operator import itemgetter
ec2_client = boto3.client("ec2", region_name = "eu-central-1")
ec2_resource = boto3.resource("ec2", region_name = "eu-central-1")
instance_id = ec2_client.describe_instances(
    Filters=[
        {
            'Name': 'tag:Name',
            'Values': ['prod']
        }
    ]
)
reservations = instance_id['Reservations']
# print(reservations)
inst_id = None
for res in reservations:
    instance = res['Instances']
    for ins in instance:
        inst_id = ins['InstanceId']
        print(inst_id)


volumes = ec2_client.describe_volumes(
    Filters=[
        {
            'Name': 'attachment.instance-id',
            'Values': [inst_id]
        },
        {
            'Name': 'attachment.device',
            'Values': ['/dev/xvda']
        }
    ]
)
instance_volume = volumes['Volumes'][0]

snapshots = ec2_client.describe_snapshots(
    OwnerIds = ['self'],
    Filters = [
        {
            'Name': 'volume-id',
            'Values': [instance_volume['VolumeId']]
        }
    ]
)
# print(snapshots)

latest_snapshot = sorted(snapshots['Snapshots'], key = itemgetter('StartTime'), reverse=True)[0]
print(latest_snapshot['StartTime'])

new_volume = ec2_client.create_volume(
    AvailabilityZone='eu-central-1b',
    SnapshotId=latest_snapshot['SnapshotId'],
    TagSpecifications=[
            {
                'ResourceType': 'volume',
                'Tags': [
                    {
                        'Key': 'Name',
                        'Value': 'prods'
                    },
                ]
            }
    ]
)
while True:
    vol = ec2_resource.Volume(new_volume['VolumeId'])
    print(vol.state)
    if vol.state == 'available':
        ec2_resource.Instance(inst_id).attach_volume(
            VolumeId=new_volume['VolumeId'],
            Device='/dev/sdz'
        )
        break
"""













