.. ----- docs/index.rst -----

aqikit documentation
====================

**aqikit** summarises hourly PM2.5 readings from air-quality
monitoring stations and classifies them into the national
air-quality categories.

.. toctree::
   :maxdepth: 2

   usage
   api

.. ----- docs/usage.rst -----

Usage
=====

Install the package and run the report on a file of readings:

.. code-block:: console

   $ pip install aqikit
   $ aqi-report data/sample.npz

From Python:

.. doctest::

   >>> from aqikit import category
   >>> category(75.0)
   'Moderate'

.. ----- docs/api.rst -----

API reference
=============

.. automodule:: aqikit.analysis
   :members: category, daily_means, exceedance_hours, summarise
