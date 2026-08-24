import boto3
from operator import itemgetter
ec2_client=boto3.client('ec2', region_name='eu-west-3')
ec2_resource=boto3.resource('ec2', region_name='eu-west-3')

# instance_ids=[]
# prod_instance=ec2_client.describe_instances(
#     Filters=[
#         {
#             'Name': 'tag:Name',
#             'Values': ['prod']
#         }
#     ]
# )
#
# reservations=prod_instance['Reservations']
#
# print(reservations)
# for res in reservations:
#     instances=res['Instances']
#     for ins in instances:
#         instance_ids.append(ins['InstanceId'])

#           OR
# we remove (instance_ids=[]), then:
# reservations=prod_instance['Reservations']
# inst_id = None
# for res in reservations:
#     instances=res['Instances']
#     for ins in instances:
#             inst_id = ins['InstanceId']

instance_ids = "i-0ca3d12fa0ecd5323"

volumes=ec2_client.describe_volumes(
    Filters=[
        {
            'Name': 'attachment.instance-id',
            'Values': [instance_ids]
        }
    ]
)
print(volumes)
instance_volume=volumes['Volumes'][0]
print(volumes['Volumes'])
print(instance_volume)

snapshots=ec2_client.describe_snapshots(
    OwnerIds=['self'],
    Filters=[
        {
            'Name': 'volume-id',
            'Values': [instance_volume['VolumeId']]
        }
    ]
)
latest_snapshot=sorted(snapshots['Snapshots'], key=itemgetter('StartTime'), reverse=True)[0]
print(latest_snapshot['StartTime'])

new_volume=ec2_client.create_volume(
    SnapshotId=latest_snapshot['SnapshotId'],
    AvailabilityZone='eu-west-3a',
    TagSpecifications=[
            {
                'ResourceType': 'volume',
                'Tags': [
                    {
                        'Key': 'Name',
                        'Value': 'prod'
                    },
                ]
            },
    ]
)
while True:
    vol=ec2_resource.Volume(new_volume['VolumeId'])
    print(vol.state)
    if vol.state == 'available':
        ec2_resource.Instance(instance_ids).attach_volume(
            Device='/dev/xvdb',
            VolumeId=new_volume['VolumeId']
        )
        break














