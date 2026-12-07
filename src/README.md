This `README.md` file explains what is in the code at the time of the deliverable on the 7th of December.

Here I will not describe how to set up the safe environment, just what is in the relevant files.

The file in which the latest version of the attack exists is `attack.py`. This file contains many comments explaining what every part of the code does. Every part of the code inside `attack.py` is relevant to either making the attack work or debugging the attack. It also contains some TODO's I have included that I believe are necessary for the next steps of compiling the attack. 

The file `test.py` is where I have assembled the parts of the attack. This is where I experimented with making the ARP packet, discovery of the gateways IP and MAC, victim IP and MAC discovery, etc. This file can be ignored, as it is just many ideas and trials I ran that helped me write the code in `attack.py`
