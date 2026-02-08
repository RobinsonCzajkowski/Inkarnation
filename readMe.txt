Inkarnation is currently playable at infinite-card.net/inkarnation/game

To Run Inkarnation locally, you may open the Godot Project folder in Godot and run it that way
You may also use python -m http.server 5500 in the HTML_Client folder and then connect by typing localhost http://localhost:5500/ in a web browser

Inkarnation as is, will connect to the Server hosting the LLMs. This is how we keep control of the API key

If you want to run the server locally, you can use
pip install requirements.txt
python server.py
in the Server folder.

You will then need to change the host name in the Godot Scripts/client.gd in order to make Godot see the local server instead