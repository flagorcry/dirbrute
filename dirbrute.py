import requests
import sys

def brute(url, wordlist):
    for word in wordlist:
        try:
            target_url = "{}/{}".format(url, word.strip())
            response = requests.get(target_url)
            code = response.status_code
            if code != 404:
                print("{} -------> {}".format(target_url,code))
        except KeyboardInterrupt:
            sys.exit(0)
        except:
            pass

if __name__ == "__main__":
    url = sys.argv[1]
    wordlist = sys.argv[2]
    with open(wordlist, "r") as f:
        wordlist = f.readlines()

    brute(url,wordlist)


