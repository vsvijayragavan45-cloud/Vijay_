import configparser

config = configparser.RawConfigParser()
config.read(".\\Configurations\\config.ini")

class ReadConfig():
    @staticmethod
    def getapplicationURL():
        url = config.get('common info','Base_url')
        return url

    @staticmethod
    def username():
        username = config.get('common info', 'username')
        return username

    @staticmethod
    def password():
        password = config.get('common info', 'password')
        return password
