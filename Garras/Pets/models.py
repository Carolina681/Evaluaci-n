from django.db import models

class Persona(models.Model):
    id_persona = models.IntegerField(primary_key=True) 
    nombre = models.CharField(max_length=45)
    apellido = models.CharField(max_length=45)

    class Meta:
        managed = False  
        db_table = 'persona'

    def __str__(self):
        return f'{self.nombre} {self.apellido}'


class Tipo(models.Model):
    id_tipo = models.IntegerField(primary_key=True) 
    cargo  = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'tipo'

    def __str__(self):
        return self.cargo


class Usuario(models.Model):
    id_persona = models.OneToOneField(
        Persona,
        on_delete=models.DO_NOTHING,
        db_column='id_persona',
        primary_key=True,
        related_name='usuario_reg'
    )
    id_tipo = models.ForeignKey(
        Tipo,
        on_delete=models.DO_NOTHING,
        db_column='id_tipo',
        related_name='usuarios'
    )
    usuario = models.CharField(max_length=45)
    password = models.CharField(db_column='password', max_length=45)

    class Meta:
        managed = False
        db_table = 'usuario'
        indexes = [
            models.Index(fields=['usuario']),
        ]

    def __str__(self):
        return self.usuario


class Persona(models.Model):
    id_persona = models.IntegerField(primary_key=True) 
    nombre = models.CharField(max_length=45)
    apellido = models.CharField(max_length=45)

    class Meta:
        managed = False  
        db_table = 'persona'

    def __str__(self):
        return f'{self.nombre} {self.apellido}'


class Tipo(models.Model):
    id_tipo = models.IntegerField(primary_key=True) 
    cargo  = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'tipo'

    def __str__(self):
        return self.cargo


class Usuario(models.Model):
    id_persona = models.OneToOneField(
        Persona,
        on_delete=models.DO_NOTHING,
        db_column='id_persona',
        primary_key=True,
        related_name='usuario_reg'
    )
    id_tipo = models.ForeignKey(
        Tipo,
        on_delete=models.DO_NOTHING,
        db_column='id_tipo',
        related_name='usuarios'
    )
    usuario = models.CharField(max_length=45)
    password = models.CharField(db_column='password', max_length=45)

    class Meta:
        managed = False
        db_table = 'usuario'
        indexes = [
            models.Index(fields=['usuario']),
        ]

    def __str__(self):
        return self.usuario

