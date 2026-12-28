package com.furuarc.app

import androidx.core.content.FileProvider

/** Kelas sendiri supaya tidak bentrok dengan FileProvider milik TL Projek K saat manifest digabung. */
class FuruFileProvider : FileProvider()
