import boto3
import schedule
client=boto3.client('eks', region_name='eu-west-3')

def check_eks_status():
    clusters=client.list_clusters()['clusters']
    # print(clusters['clusters'])
    for cluster in clusters:
        response=client.describe_cluster(
            name=cluster
        )
        cluster_info=response['cluster']
        cluster_status=response['cluster']['status']
        cluster_endpoint=response['cluster']['endpoint']
        cluster_version=response['cluster']['version']

        print(f"Cluster {cluster} status is {cluster_status}")
        print(f"Cluster endpoint: {cluster_endpoint}")
        print(f"Cluster version: {cluster_version}")

schedule.every(20).seconds.do(check_eks_status)
while True:
    schedule.run_pending()



