% Sample MATLAB Script for RT-LAB Testing
% Compatible with MATLAB R2012b and RT-LAB v11
% Author: Auto-generated test file
% Date: 2025-10-29

function test_rtlab_basic()
    % Basic test script for RT-LAB integration
    
    fprintf('Starting RT-LAB Basic Test\n');
    fprintf('MATLAB Version: %s\n', version);
    fprintf('Date: %s\n', datestr(now));
    
    % Test 1: Basic MATLAB operations
    fprintf('\n=== Test 1: Basic MATLAB Operations ===\n');
    a = 1:10;
    b = sin(a);
    fprintf('Created vectors: a (1x10), b (1x10)\n');
    fprintf('Mean of b: %f\n', mean(b));
    
    % Test 2: Matrix operations
    fprintf('\n=== Test 2: Matrix Operations ===\n');
    A = magic(5);
    fprintf('Created 5x5 magic matrix\n');
    fprintf('Determinant: %f\n', det(A));
    
    % Test 3: Plot generation (for validation)
    fprintf('\n=== Test 3: Plot Generation ===\n');
    figure('Visible', 'off');
    plot(a, b, 'b-', 'LineWidth', 2);
    xlabel('X Values');
    ylabel('Sin(X)');
    title('Test Plot - Sin Function');
    grid on;
    saveas(gcf, 'test_plot.png');
    fprintf('Plot saved as: test_plot.png\n');
    close all;
    
    % Test 4: File I/O
    fprintf('\n=== Test 4: File I/O ===\n');
    test_data = struct('time', datestr(now), 'values', a, 'results', b);
    save('test_data.mat', 'test_data');
    fprintf('Data saved to: test_data.mat\n');
    
    fprintf('\n=== All Tests Completed Successfully ===\n');
end

% Execute the function
test_rtlab_basic();
