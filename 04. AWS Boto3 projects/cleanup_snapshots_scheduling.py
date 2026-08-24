import boto3
from operator import itemgetter
import schedule
ec2_client=boto3.client('ec2', region_name='eu-west-3')
def cleanup_snapshots():
    snapshots=ec2_client.describe_snapshots(
        OwnerIds=['self']
    )
    # print(snapshots['Snapshots'])
    sorted_by_date=sorted(snapshots['Snapshots'], key=itemgetter('StartTime'), reverse=True)
    # for snap in snapshots['Snapshots']:
    #     print(snap['StartTime'])
# print("#####")
    for snap in sorted_by_date[2:]:
        response=ec2_client.delete_snapshot(
            SnapshotId=snap['SnapshotId']
        )
        # print(snap['SnapshotId'])
        # print(snap['StartTime'])
        print(response)

schedule.every().day.do(cleanup_snapshots)
while True:
    schedule.run_pending()