#!/usr/bin/env python3
import http.server
import socketserver
import os
import webbrowser
from urllib.parse import urlparse

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
	def do_GET(self):
		# Parse the URL
		parsed_path = urlparse(self.path)

		# Route handling
		if parsed_path.path == '/' or parsed_path.path == '':
			# Serve index.html for root path
			self.path = '/index.html'

		# Call parent method to handle the request
		return http.server.SimpleHTTPRequestHandler.do_GET(self)

	def log_message(self, format, *args):
		# Custom logging
		print(f"[{self.address_string()}] {format % args}")

def run_server(port=8000):
	# Change to the directory where this script is located
	os.chdir(os.path.dirname(os.path.abspath(__file__)))

	# Create the server
	with socketserver.TCPServer(("", port), CustomHTTPRequestHandler) as httpd:
		print(f"Server running at http://localhost:{port}")
		print(f"Serving files from: {os.getcwd()}")
		print("Press Ctrl+C to stop the server")

		# Try to open the browser automatically
		try:
			webbrowser.open(f'http://localhost:{port}')
		except:
			pass

		# Start the server
		try:
			httpd.serve_forever()
		except KeyboardInterrupt:
			print("\nServer stopped.")
			httpd.shutdown()

if __name__ == "__main__":
	import sys

	# Allow custom port via command line argument
	port = 8000
	if len(sys.argv) > 1:
		try:
			port = int(sys.argv[1])
		except ValueError:
			print("Invalid port number. Using default port 8000.")

	run_server(port)