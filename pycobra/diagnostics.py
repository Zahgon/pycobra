# Licensed under the MIT License - https://opensource.org/licenses/MIT
from sklearn.metrics import mean_squared_error, accuracy_score

import itertools
import numpy as np
from pycobra.cobra import Cobra
from pycobra.ewa import Ewa
from pycobra.classifiercobra import ClassifierCobra
from pycobra.kernelcobra import KernelCobra

import math
import logging

logger = logging.getLogger('pycobra.diagnostics')


class Diagnostics():
    """
    Optimization of hyperparameters, and error details.
    """
    def __init__(self, aggregate, X_test=None, y_test=None, load_MSE=False, random_state=None):
        """
        Parameters
        ----------
        aggregate: pycobra.cobra.Cobra or pycobra.cobra.Ewa object
            aggregate on which we want to run our analysis on.

        X_test : array-like, shape = [n_samples, n_features], optional.
            Testing data.

        y_test : array-like, shape = [n_samples], optional.
            Test data target values.

        load_MSE: bool, optional
            loads MSE and error bound values into diagnostics object.

        random_state: integer or a numpy.random.RandomState object.
            Set the state of the random number generator to pass on to shuffle and loading machines, to ensure
            reproducibility of your experiments, for example.
        """
        self.aggregate = aggregate
        # X_test and y_test is only to compare MSEs of machines.
        self.X_test = X_test
        self.y_test = y_test

        if load_MSE and X_test is not None and type(self.aggregate) is not ClassifierCobra:
            self.load_MSE()

        if type(self.aggregate) is ClassifierCobra and load_MSE:
            self.load_errors()

        self.random_state = random_state
        if self.random_state is None:
            self.random_state = self.aggregate.random_state


    def load_MSE(self):
        """
        Computes MSE and error bound for each Machine based on test data.

        Returns
        -------
        self : returns an instance of self.

        """
        pass

    def load_errors(self):
        """
        Computes accuracy score for each Machine based on test data.

        Returns
        -------
        self : returns an instance of self.

        """
        pass

    def optimal_alpha(self, X, y, single=False, epsilon=None, info=False):
        """
        Find the optimal alpha for testing data for the COBRA predictor.

        Parameteres
        -----------

        X: array-like, [n_features]
            Vector for which we want optimal alpha values

        y: float
            Target value for query to compare.

        single: boolean, optional
            Option to calculate optimal alpha for a single query point instead.

        info: bool, optional
            Returns MSE dictionary for each alpha value

        epsilon: float, optional
            fixed epsilon value to help determine optimal alpha.

        Returns
        -------

        MSE: dictionary mapping alpha with mean squared errors
        opt: optimal alpha combination

        """
        pass


    def optimal_machines(self, X, y, single=False, epsilon=None, info=False):
        """
        Find the optimal combination of machines for testing data for the COBRA predictor.

        Parameteres
        -----------

        X: array-like, [n_features]
            Vector for which we want optimal machine combinations.

        y: float
            Target value for query to compare.

        single: boolean, optional
            Option to calculate optimal machine combinations for a single query point instead.

        info: bool, optional
            Returns MSE dictionary for each machine combination value

        epsilon: float, optional
            fixed epsilon value to help determine optimal machines.

        Returns
        -------

        MSE: dictionary mapping machines with mean squared errors
        opt: optimal machines combination

        """
        pass


    def optimal_epsilon(self, X, y, line_points=200, info=False):
        """
        Find the optimal epsilon value for the COBRA predictor.

        Parameteres
        -----------

        X: array-like, [n_features]
            Vector for which we want for optimal epsilon.

        y: float
            Target value for query to compare.

        line_points: integer, optional
            Number of epsilon values to traverse the grid.

        info: bool, optional
            Returns MSE dictionary for each epsilon value.

        Returns
        -------

        MSE: dictionary mapping epsilon with mean squared errors
        opt: optimal epsilon value

        """
        pass


    def optimal_split(self, X, y, split=None, epsilon=None, info=False, graph=False):

        """
        Find the optimal combination split (D_k, D_l) for fixed epsilon value for the COBRA predictor.

        Parameteres
        -----------

        X: array-like, [n_features]
            Vector for which we want for optimal split.

        y: float
            Target value for query to compare.

        epsilon: float, optional.
            fixed epsilon value to help determine optimal machines.

        split: list, optional.
            D_k, D_l break-up to calculate MSE

        info: bool, optional.
            Returns MSE dictionary for each split.

        graph: bool, optional.
            Plots graph of MSE vs split

        Returns
        -------

        MSE: dictionary mapping split with mean squared errors
        opt: optimal epsilon value

        """
        pass


    def optimal_alpha_grid(self, X, y, line_points=200, info=False):
        """
        Find the optimal epsilon and alpha for a single query point for the COBRA predictor.

        Parameteres
        -----------

        X: array-like, [n_features]
            Vector for which we want optimal alpha and epsilon values

        y: float
            Target value for query to compare.

        line_points: integer, optional
            Number of epsilon values to traverse the grid.

        info: bool, optional
            Returns MSE dictionary for each epsilon/alpha value

        Returns
        -------

        MSE: dictionary mapping (alpha, epsilon) with mean squared errors
        opt: optimal epislon/alpha combination

        """
        pass


    def optimal_machines_grid(self, X, y, line_points=200, info=False):
        """
        Find the optimal epsilon and machine-combination for a single query point for the COBRA predictor.

        Parameteres
        -----------

        X: array-like, [n_features]
            Vector for which we want optimal machines and epsilon values

        y: float
            Target value for query to compare.

        line_points: integer, optional
            Number of epsilon values to traverse the grid.

        info: bool, optional
            Returns MSE dictionary for each epsilon/machine value.

        Returns
        -------

        MSE: dictionary mapping (machine combination, epsilon) with mean squared errors
        opt: optimal epislon/machine combination

        """
        pass


    def optimal_beta(self, X, y, betas=None, info=False):
        """
        Find the optimal beta value for the Ewa predictor.

        Parameteres
        -----------

        X: array-like, [n_features]
            Vector for which we want for optimal beta.

        y: float
            Target value for query to compare.

        betas: list, optional
            List of beta values to iterate over for optimal beta.

        info: bool, optional
            Returns MSE dictionary for each beta value.

        Returns
        -------

        MSE: dictionary mapping epsilon with mean squared errors
        opt: optimal beta value

        """
        pass


    def optimal_kernelbandwidth(self, X, y, bandwidths=None, info=False):
        """
        Find the optimal bandwidth value for the KernelCobra predictor.

        Parameteres
        -----------

        X: array-like, [n_features]
            Vector for which we want for optimal bandwidths.

        y: float
            Target value for query to compare.

        bandwidths: list, optional
            List of bandwidth values to iterate over for optimal bandwidth.

        info: bool, optional
            Returns MSE dictionary for each bandwidth value.

        Returns
        -------

        MSE: dictionary mapping epsilon with mean squared errors
        opt: optimal bandwidth value

        """
        pass
