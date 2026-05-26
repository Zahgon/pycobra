# Licensed under the MIT License - https://opensource.org/licenses/MIT
import math
import itertools

import numpy as np
import pandas as pd
import seaborn as sns

import matplotlib.pyplot as plt
import matplotlib.cm as cm
import random
from scipy.spatial import Voronoi, voronoi_plot_2d
from sklearn.metrics import mean_squared_error, accuracy_score
from sklearn.utils import shuffle

from pycobra.diagnostics import Diagnostics
from pycobra.cobra import Cobra
from pycobra.kernelcobra import KernelCobra

from pycobra.ewa import Ewa
from pycobra.classifiercobra import ClassifierCobra

from collections import OrderedDict

import logging

logger = logging.getLogger('pycobra.visualisation')


def create_labels(indice_info):
    """
    Helper method to create labels for plotting.

    Parameters
    ----------

    indice_info: list of strings
        List of machine names

    Return
    ------

    label: string
        Serves as a label during plotting.
    """
    pass


def gen_machine_colors(only_colors=False, num_colors=None, indice_info=None, rgb=False, plot_machines=None, colors=None):
    """
    Helper method to create a machine combinations to color dictionary, or a list of colors.

    Parameters
    ----------

    indice_info: dictionary, optional
        Dictionary which is a result of running pycobra.visualisation.indice_info. Maps indices to combinations of machines.

    only_colors: bool, optional
        Option to return only a list of colors

    num_colors: int, optional
        Number of colors to be returned if using only_colors

    rgb : bool, optional
        Creates dictionary based on machine used and r, g, b, a scheme.

    plot_machines: list of strings, optional
        List of machines to use in rgb coloring.

    colors: list of strings, optional
        List of colors to be used for pairing with machine_combinations

    Return
    ------

    machine_colors: dictionary
        Dictionary mapping machine combinations and color.
    """
    pass


def voronoi_finite_polygons_2d(vor, radius=None):
    """
    Code originally written by pv: https://gist.github.com/pv/8036995.
    Helper method for voronoi.
    Reconstruct infinite voronoi regions in a 2D diagram to finite
    regions.

    Parameters
    ----------
    vor : Voronoi
        Input diagram
    radius : float, optional
        Distance to 'points at infinity'.

    Returns
    -------
    regions : list of tuples
        Indices of vertices in each revised Voronoi regions.
    vertices : list of tuples
        Coordinates for revised Voronoi vertices. Same as coordinates
        of input vertices, with 'points at infinity' appended to the
        end.

    """
    pass


class Visualisation():
    """
    Plots and visualisations of COBRA aggregates.
    If X_test and y_test is loaded, you can run the plotting functions with no parameters.
    """
    def __init__(self, aggregate, X_test, y_test, plot_size=8, estimators={}, random_state=None, **kwargs):
        """
        Parameters
        ----------
        aggregate: pycobra.cobra.Cobra or pycobra.cobra.Ewa object
            aggregate on which we want to run our analysis on.

        X_test : array-like, shape = [n_samples, n_features].
            Testing data.

        y_test : array-like, shape = [n_samples].
            Test data target values.

        plot_size: int, optional
            Size of matplotlib plots.

        estimators: list, optional
            List of machine objects to visualise. Default is machines used in aggregate.

        """
        self.aggregate = aggregate
        self.X_test = X_test
        self.y_test = y_test
        self.plot_size = plot_size
        self.estimators = estimators
        # load results so plotting doesn't need parameters
        self.kwargs = kwargs
        self.machine_test_results = {}
        self.machine_MSE = {}
        
        if len(self.estimators) == 0:
            self.estimators = self.aggregate.estimators_

        # if we are visualising ClassifierCobra then we must use accuracy score instead of MSE
        if type(aggregate) is ClassifierCobra:
            self.machine_test_results["ClassifierCobra"] = self.aggregate.predict(self.X_test)
            self.machine_error["ClassifierCobra"] = 1 - accuracy_score(self.y_test, self.machine_test_results["ClassifierCobra"])
            for machine in self.estimators_:
                self.machine_test_results[machine] = self.estimators_[machine].predict(self.X_test)
                # add MSE
                self.machine_error[machine] = 1 - accuracy_score(self.y_test, self.machine_test_results[machine])


        names_dict = {Cobra: "Cobra", Ewa: "EWA", KernelCobra: "KernelCobra"}
        for name in names_dict:
            if type(aggregate) == name:
                if type(aggregate) == KernelCobra:
                    self.machine_test_results[names_dict[name]] = self.aggregate.predict(self.X_test, bandwidth=kwargs["bandwidth_kernel"])
                else:
                    self.machine_test_results[names_dict[name]] = self.aggregate.predict(self.X_test)
                self.machine_MSE[names_dict[name]] = mean_squared_error(self.y_test, self.machine_test_results[names_dict[name]])            

        for machine in self.estimators:
            if type(self.estimators[machine]) == KernelCobra:
                self.machine_test_results[machine] = self.estimators[machine].predict(self.X_test, bandwidth=kwargs["bandwidth_kernel"])
            else:
                self.machine_test_results[machine] = self.estimators[machine].predict(self.X_test)
            self.machine_MSE[machine] = mean_squared_error(self.y_test, self.machine_test_results[machine])


        self.random_state = random_state
        if self.random_state is None:
            self.random_state = self.aggregate.random_state


    def plot_machines(self, machines=None, colors=None, plot_indices=False):
        """
        Plot the results of the machines versus the actual answers (testing space).

        Parameters
        ----------
        machines: list, optional
            List of machines to plot.
        colors: list, optional
            Colors of machines.
        plot_indices: boolean, optional.
            Plots truth values against indices.

        """
        pass


    def QQ(self, machine="Cobra"):
        """
        Plots the machine results vs the actual results in the form of a QQ-plot.

        Parameters
        ----------
        machine: string, optional
            Name of machine to perform QQ-plot.
        """
        pass


    def boxplot(self, reps=100, info=False, dataframe=None, kind="normal"):
        """
        Plots boxplots of machines.

        Parameters
        ----------
        reps: int, optional
            Number of times to repeat experiments for boxplot.

        info: boolean, optional
            Returns data 

        """
        pass

    def indice_info(self, X_test=None, y_test=None, epsilon=None, line_points=200):
        """
        Method to return information about each indices (query) optimal machines for testing data.

        Parameters
        ----------
        epsilon: float, optional
            Epsilon value to use for diagnostics

        line_points: int, optional
            if epsilon is not passed, optimal epsilon is found per point.

        Returns
        -------

        indice_info: dicitonary mapping indice to optimal machines.

        MSE: dictionary mapping indice to mean squared error for optimal machines for that point.

        """
        pass


    def color_cobra(self, X_test=None, y_test=None, line_points=200, epsilon=None, indice_info=None, plot_machines=["ridge", "lasso", "random_forest", "tree"], single=False, machine_colors=None):
        """
        Plot the input space and color query points based on the optimal machine used for that point.

        Parameters
        ----------
        epsilon: float, optional
            Epsilon value to use for diagnostics. Used to find indice_info if it isn't passed.

        line_points: int, optional
            if epsilon is not passed, optimal epsilon is found per point. Used to find indice_info if it isn't passed.

        indice_info: dicitonary, optional
            dictionary mapping indice to optimal machines.

        plot_machines: list, optional
            list of machines to be plotted.

        single: bool, optional
            plots a single plot with each machine combination.

        machine_colors: dictionary, optional
            Depending on the kind of coloring, a dictionary mapping machines to colors.

        """
        pass

    def voronoi(self, X_test=None, y_test=None, line_points=200, epsilon=None, indice_info=None, MSE=None, plot_machines=["ridge", "lasso", "random_forest", "tree"], machine_colors=None, gradient=False, single=False):
        """
        Plot the input space and color query points as a Voronoi Tesselation based on the optimal machine used for that point.

        Parameters
        ----------
        epsilon: float, optional
            Epsilon value to use for diagnostics. Used to find indice_info if it isn't passed.
     
        line_points: int, optional
            if epsilon is not passed, optimal epsilon is found per point. Used to find indice_info if it isn't passed.

        indice_info: dicitonary, optional
            dictionary mapping indice to optimal machines.
      
        MSE: dictionary, optional
            dictionary mapping indice to mean-squared error for optimal machines

        plot_machines: list, optional
            list of machines to be plotted.

        single: bool, optional
            plots a single plot with each machine combination.

        gradient: bool, optional
            instead of aggregating optimal machines, plots a colored plot for each machine,
            shaded according to the mean-squared error of that "region"

        machine_colors: dictionary, optional
            Depending on the kind of coloring, a dictionary mapping machines to colors.
        """
        pass
