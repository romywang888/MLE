import numpy as np


def sigmoid(x):
    """Sigmoid activation function"""
    return 1 / (1 + np.exp(-x))


class NeuralNetwork:
    """
    A simple neural network for XNOR operation.
    Architecture: 2 inputs -> 2 hidden neurons -> 1 output
    """

    def __init__(self):
        # Weights from input layer to hidden layer (2x2 matrix)
        # First row: weights for hidden neuron 1
        # Second row: weights for hidden neuron 2
        self.weights_input_hidden = np.array([
            [10, 10],    # Hidden neuron 1: AND gate (fires when x1=1 AND x2=1)
            [-10, -10]   # Hidden neuron 2: NOR gate (fires when x1=0 AND x2=0)
        ])

        # Biases for hidden layer (2 neurons)
        self.bias_hidden = np.array([-15, 5])

        # Weights from hidden layer to output layer (2x1 matrix)
        # OR gate: fires when either hidden neuron is active
        self.weights_hidden_output = np.array([10, 10])

        # Bias for output layer (1 neuron)
        self.bias_output = np.array([-5])

    def forward_propagation(self, X):
        """
        Perform forward propagation through the network.

        Args:
            X: Input array of shape (2,) representing [x1, x2]

        Returns:
            output: The network's output (probability)
            hidden: Hidden layer activations (for debugging)
        """
        # Calculate hidden layer activations
        # hidden = sigmoid(X · W^T + b)
        hidden_input = np.dot(X, self.weights_input_hidden.T) + self.bias_hidden
        hidden_output = sigmoid(hidden_input)

        # Calculate output layer activation
        # output = sigmoid(hidden · W + b)
        final_input = np.dot(hidden_output, self.weights_hidden_output) + self.bias_output
        final_output = sigmoid(final_input)

        return final_output[0], hidden_output

    def predict(self, X):
        """
        Make a binary prediction (0 or 1) based on threshold of 0.5

        Args:
            X: Input array of shape (2,) representing [x1, x2]

        Returns:
            Binary prediction (0 or 1)
        """
        output, _ = self.forward_propagation(X)
        return 1 if output >= 0.5 else 0


def test_xnor():
    """Test the neural network on all possible XNOR inputs"""
    # Create the neural network
    nn = NeuralNetwork()

    # Define all possible input combinations for XNOR
    test_cases = [
        ([0, 0], 1),  # 0 XNOR 0 = 1
        ([0, 1], 0),  # 0 XNOR 1 = 0
        ([1, 0], 0),  # 1 XNOR 0 = 0
        ([1, 1], 1),  # 1 XNOR 1 = 1
    ]

    print("=" * 70)
    print("XNOR Neural Network - Forward Propagation Test")
    print("=" * 70)
    print("\nNetwork Architecture:")
    print("  - Input Layer: 2 neurons (x1, x2)")
    print("  - Hidden Layer: 2 neurons with sigmoid activation")
    print("  - Output Layer: 1 neuron with sigmoid activation")
    print("\n" + "=" * 70)
    print(f"{'x1':^6} | {'x2':^6} | {'Expected':^10} | {'Output':^10} | {'Prediction':^12} | {'Result':^8}")
    print("=" * 70)

    all_correct = True

    for inputs, expected in test_cases:
        X = np.array(inputs)
        output, hidden = nn.forward_propagation(X)
        prediction = nn.predict(X)

        is_correct = (prediction == expected)
        all_correct = all_correct and is_correct

        result = "✓ PASS" if is_correct else "✗ FAIL"

        print(f"{inputs[0]:^6} | {inputs[1]:^6} | {expected:^10} | {output:^10.6f} | {prediction:^12} | {result:^8}")

    print("=" * 70)

    if all_correct:
        print("\n✓ SUCCESS: All test cases passed!")
        print("The neural network correctly implements the XNOR operation.")
    else:
        print("\n✗ FAILURE: Some test cases failed.")

    print("\n" + "=" * 70)
    print("XNOR Truth Table (Reference):")
    print("=" * 70)
    print("  0 XNOR 0 = 1  (both inputs are the same)")
    print("  0 XNOR 1 = 0  (inputs are different)")
    print("  1 XNOR 0 = 0  (inputs are different)")
    print("  1 XNOR 1 = 1  (both inputs are the same)")
    print("=" * 70)


def main():
    test_xnor()


if __name__ == "__main__":
    main()
