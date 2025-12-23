from flask import render_template, redirect, url_for, flash, request
from app.forms.post_forms import CreatePostForm, UpdatePostForm
from app.services.post_service import PostService


class PostController:

    @staticmethod
    def list_all_posts():
        """Affiche tous les posts"""
        posts, _ = PostService.list_all_posts()
        return render_template("post/list_all_posts.html", posts=posts)

    @staticmethod
    def get_post_by_id(post_id):
        """Affiche un post spécifique"""
        post, status = PostService.get_post_by_id(post_id)
        if status != 200:
            flash(post["error"], "danger")
            return redirect(url_for("post.list_all_posts"))
        return render_template("post/post_details.html", post=post)

    @staticmethod
    def create_post():
        """Création d'un post via formulaire"""
        form = CreatePostForm()
        if form.validate_on_submit():
            title = form.title.data
            content = form.content.data
            user_id = form.user_id.data

            result, status = PostService.create_post(title, content, user_id)
            if status == 201:
                flash(result["message"], "success")
                return redirect(url_for("post.list_all_posts"))
            flash(result["error"], "danger")

        return render_template("post/create_post.html", form=form)

    @staticmethod
    def update_post(post_id):
        """Mise à jour d'un post via formulaire"""
        post, status = PostService.get_post_by_id(post_id)
        if status != 200:
            flash(post["error"], "danger")
            return redirect(url_for("post.list_all_posts"))

        form = UpdatePostForm(obj=post)
        if form.validate_on_submit():
            title = form.title.data
            content = form.content.data
            current_user_id = form.user_id.data

            result, status = PostService.update_post(post_id, title, content, current_user_id)
            if status == 200:
                flash(result["message"], "success")
                return redirect(url_for("post.list_all_posts"))
            flash(result["error"], "danger")

        return render_template("post/update_post.html", form=form, post=post)

    @staticmethod
    def delete_post(post_id):
        """Supprime un post"""
        current_user_id = request.form.get("user_id")
        result, status = PostService.delete_post(post_id, int(current_user_id))
        if status == 200:
            flash(result["message"], "success")
        else:
            flash(result["error"], "danger")
        return redirect(url_for("post.list_all_posts"))
