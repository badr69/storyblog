from flask import render_template, redirect, url_for, flash, request
from app.forms.post_forms import CreatePostForm, UpdatePostForm
from app.services.post_service import PostService
from app.utils.security import sanitize_html, detect_sql_injection

class PostController:

    @staticmethod
    def list_all_posts():
        posts = PostService.list_all_posts()
        return render_template("post/list.html", posts=posts)

    @staticmethod
    def get_post_by_id(post_id):
        post = PostService.get_post_by_id(post_id)
        if not post:
            return "Post not found", 404
        return render_template("post/detail.html", post=post)

    @staticmethod
    def create_post():
        form = CreatePostForm()
        if form.validate_on_submit():
            title = sanitize_html(form.title.data)
            content = sanitize_html(form.content.data)
            user_id = form.user_id.data

            if detect_sql_injection(title) or detect_sql_injection(content):
                flash("Entrée invalide détectée", "danger")
                return render_template("post/create.html", form=form)

            success, msg = PostService.create_post(title, content, user_id)
            if success:
                flash("Post créé avec succès", "success")
                return redirect(url_for("post.list_all_posts"))
            flash(msg, "danger")

        return render_template("post/create.html", form=form)

    @staticmethod
    def update_post(post_id):
        post = PostService.get_post_by_id(post_id)
        if not post:
            return "Post not found", 404

        form = UpdatePostForm(obj=post)
        if form.validate_on_submit():
            title = sanitize_html(form.title.data)
            content = sanitize_html(form.content.data)

            if detect_sql_injection(title) or detect_sql_injection(content):
                flash("Entrée invalide détectée", "danger")
                return render_template("post/update.html", form=form, post=post)

            success, msg = PostService.update_post(post_id, title, content)
            if success:
                flash("Post mis à jour", "success")
                return redirect(url_for("post.list_all_posts"))
            flash(msg, "danger")

        return render_template("post/update.html", form=form, post=post)

    @staticmethod
    def delete_post(post_id):
        success, msg = PostService.delete_post(post_id)
        if success:
            flash("Post supprimé", "success")
        else:
            flash(msg, "danger")
        return redirect(url_for("post.list_all_posts"))
