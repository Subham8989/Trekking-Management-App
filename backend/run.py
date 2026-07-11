from dotenv import load_dotenv
load_dotenv()

from .api import create_app
from .config import Config
from .api.utils.CheckAdminStatusUtil import check_admin_status


app = create_app(Config)

@app.cli.command('create-admin')
def create_admin():
  check_admin_status()

if __name__ == "__main__":
  app.run(debug=True)