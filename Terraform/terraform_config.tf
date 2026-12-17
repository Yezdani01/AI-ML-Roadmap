terraform{
    required_providers{
        aws = {
            source = "hashicorp/aws"
            version = "5.54.1"
        }
    }
}

provider "aws"{
    region = "eu-north-1"
}

resource "aws_instance" "myserver" {
    ami = "ami-02fdadsfa94d" #our ami-  amazon machine image
    instance_type = "t3.micro"

    tags = {
        Name = "MyServer"
    }
}