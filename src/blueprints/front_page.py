from pathlib import Path

from flask import Blueprint, current_app, render_template

from forms import SearchForm
from database.functions import get_all_flowers

def create_blueprint():
    front_page = Blueprint('front_page', __name__)

    @front_page.route('/', methods=['GET', 'POST'])
    def index():
        search_form = SearchForm()
        
        if search_form.validate_on_submit():
            # Handle the search logic here
            search_query = search_form.search.data
            # TODO: Implement search functionality
            print(f"Search query: {search_query}")
        
        flowers = get_all_flowers()
        if current_app.static_folder:
            uploads_dir = Path(current_app.static_folder) / "uploads"
            for flower in flowers:
                image_filename = flower["image_filename"]
                if isinstance(image_filename, str) and (
                    Path(image_filename).name != image_filename
                    or not (uploads_dir / image_filename).is_file()
                ):
                    flower["image_filename"] = None

        return render_template(
            'front_page.html',
            search_form=search_form,
            flowers=flowers,
        )

    return front_page
