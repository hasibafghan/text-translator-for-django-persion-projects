from django.db import models
from django.utils.translation import gettext_lazy as _
from parler.models import TranslatableModel, TranslatedFields

class Category(TranslatableModel):
    translations = TranslatedFields(
        name=models.CharField( max_length=100)
    )

    class Meta:
        verbose_name = _('Category')
        verbose_name_plural = _('Categories')

    def __str__(self):
        return self.name


class Post(TranslatableModel):
    category = models.ForeignKey(Category, related_name=_('category'), on_delete=models.SET_NULL,  null=True, blank=True , default=None)
    translations = TranslatedFields(
        title=models.CharField(_('Title'), max_length=200),
        content=models.TextField(_('Content'))
    )
    created_at = models.DateTimeField(_('Created at'), auto_now_add=True)

    class Meta:
        verbose_name = _('Post')
        verbose_name_plural = _('Posts')
        ordering = ['-created_at']

    def __str__(self):
        return self.title