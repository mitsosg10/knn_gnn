"""
Author: Masoud Mokhtari

Downloads the PTB Diagnostic ECG Database found at https://www.physionet.org/content/ptbdb/1.0.0/

"""


import requests
import argparse
import wfdb
# URL of the dataset
url = "https://www.physionet.org/content/ptbdb/1.0.0/"

# Send a GET request to the URL
response = requests.get(url)

# Check if the request was successful
if response.status_code == 200:
    # Open a local file to write the content (replace "dataset.csv" with your desired file name)
    with open('dataset.csv', 'wb') as file:
        file.write(response.content)
    print("Dataset downloaded successfully!")
else:
    print(f"Failed to download dataset. Status code: {response.status_code}")



def main():
    # Command line argument parser
    parser = argparse.ArgumentParser(description='Download PTB Diagnostic Database')
    parser.add_argument('--download_path',
                        type=str,
                        required=False,
                        default="../data/",
                        help='Path to download the dataset to.')
    args = parser.parse_args()

    download_path = args.download_path

    print("Downloading the PTB Diagnostic Database into {}".format(download_path))
    wfdb.dl_database('ptbdb', download_path)
    print("Dataset successfully downloaded!")


if __name__ == "__main__":
    main()