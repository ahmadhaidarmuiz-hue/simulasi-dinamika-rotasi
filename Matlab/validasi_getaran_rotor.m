
%% =========================================================
% VALIDASI GETARAN ROTOR PYTHON DAN MATLAB
% Model: Jeffcott Rotor
% Metode Numerik: Runge-Kutta Orde 4 (RK4)
% ==========================================================

clear;
clc;
close all;

%% 1. PARAMETER MODEL

M = 1.8581;             % Massa rotor (kg)
C = 22.0293;            % Koefisien redaman (N.s/m)
K = 38804.7144;         % Kekakuan (N/m)
U = 1.0752e-4;          % Unbalance (kg.m)

alpha = pi/6;           % Sudut fase (rad)
omega = 40*pi;          % Kecepatan sudut (rad/s)

%% 2. MEMBACA DATA PYTHON

projectDir = fileparts(mfilename('fullpath'));

dataFile = fullfile(projectDir, ...
    'hasil_simulasi', 'data_getaran.csv');

if ~isfile(dataFile)
    error('File data_getaran.csv tidak ditemukan.');
end

dataPython = readmatrix(dataFile, 'NumHeaderLines', 1);

t = dataPython(:,1);

xPython  = dataPython(:,2);
vxPython = dataPython(:,3);
yPython  = dataPython(:,4);
vyPython = dataPython(:,5);

N = length(t);

%% 3. INISIALISASI KONDISI AWAL

% State:
% y(1) = perpindahan X
% y(2) = kecepatan X
% y(3) = perpindahan Y
% y(4) = kecepatan Y

state = zeros(4,N);

state(:,1) = [0; 0; 0; 0];

%% 4. PERSAMAAN DIFERENSIAL ROTOR JEFFCOTT

% Kecepatan sudut konstan sehingga:
% d(omega)/dt = 0
%
% theta(t) = omega*t

f = @(time,s) [
    s(2);

    (U*omega^2*cos(omega*time + alpha) ...
    - C*s(2) - K*s(1))/M;

    s(4);

    (U*omega^2*sin(omega*time + alpha) ...
    - C*s(4) - K*s(3))/M
];

%% 5. PERHITUNGAN RK4 MATLAB

for i = 1:N-1

    h = t(i+1) - t(i);

    k1 = f(t(i), state(:,i));

    k2 = f(t(i)+h/2, state(:,i)+h*k1/2);

    k3 = f(t(i)+h/2, state(:,i)+h*k2/2);

    k4 = f(t(i)+h, state(:,i)+h*k3);

    state(:,i+1) = state(:,i) + ...
        (h/6)*(k1 + 2*k2 + 2*k3 + k4);

end

%% 6. HASIL SIMULASI MATLAB

xMATLAB  = state(1,:)';
vxMATLAB = state(2,:)';

yMATLAB  = state(3,:)';
vyMATLAB = state(4,:)';

%% 7. PERHITUNGAN ERROR

errorX  = xMATLAB - xPython;
errorY  = yMATLAB - yPython;

errorVx = vxMATLAB - vxPython;
errorVy = vyMATLAB - vyPython;

RMSE_X = sqrt(mean(errorX.^2));
RMSE_Y = sqrt(mean(errorY.^2));

MaxError_X = max(abs(errorX));
MaxError_Y = max(abs(errorY));

RMSE_Vx = sqrt(mean(errorVx.^2));
RMSE_Vy = sqrt(mean(errorVy.^2));

MaxError_Vx = max(abs(errorVx));
MaxError_Vy = max(abs(errorVy));

%% 8. MENAMPILKAN HASIL VALIDASI

fprintf('\n============================================\n');
fprintf('       VALIDASI GETARAN PYTHON-MATLAB\n');
fprintf('============================================\n');

fprintf('Jumlah data       : %d\n', N);
fprintf('Durasi simulasi   : %.4f s\n', t(end));

fprintf('\nPERPINDAHAN SUMBU X\n');
fprintf('RMSE              : %.12e m\n', RMSE_X);
fprintf('Galat maksimum    : %.12e m\n', MaxError_X);

fprintf('\nPERPINDAHAN SUMBU Y\n');
fprintf('RMSE              : %.12e m\n', RMSE_Y);
fprintf('Galat maksimum    : %.12e m\n', MaxError_Y);

fprintf('\nKECEPATAN SUMBU X\n');
fprintf('RMSE              : %.12e m/s\n', RMSE_Vx);
fprintf('Galat maksimum    : %.12e m/s\n', MaxError_Vx);

fprintf('\nKECEPATAN SUMBU Y\n');
fprintf('RMSE              : %.12e m/s\n', RMSE_Vy);
fprintf('Galat maksimum    : %.12e m/s\n', MaxError_Vy);

fprintf('\n============================================\n');

%% 9. GRAFIK PERBANDINGAN PERPINDAHAN X

figure('Name','Validasi Perpindahan X');

plot(t, xPython*1000, 'b-', 'LineWidth', 1.8);
hold on;

plot(t, xMATLAB*1000, 'r--', 'LineWidth', 1.8);

grid on;
xlabel('Waktu (s)');
ylabel('Perpindahan X (mm)');
title('Validasi Perpindahan Rotor Sumbu X');

legend('Python RK4','MATLAB RK4','Location','best');

%% 10. GRAFIK PERBANDINGAN PERPINDAHAN Y

figure('Name','Validasi Perpindahan Y');

plot(t, yPython*1000, 'b-', 'LineWidth', 1.8);
hold on;

plot(t, yMATLAB*1000, 'r--', 'LineWidth', 1.8);

grid on;
xlabel('Waktu (s)');
ylabel('Perpindahan Y (mm)');
title('Validasi Perpindahan Rotor Sumbu Y');

legend('Python RK4','MATLAB RK4','Location','best');

%% 11. GRAFIK ORBIT ROTOR

figure('Name','Perbandingan Orbit Rotor');

plot(xPython*1000, yPython*1000, ...
    'b-', 'LineWidth', 1.8);

hold on;

plot(xMATLAB*1000, yMATLAB*1000, ...
    'r--', 'LineWidth', 1.8);

grid on;
axis equal;

xlabel('Perpindahan X (mm)');
ylabel('Perpindahan Y (mm)');

title('Perbandingan Orbit Rotor Python dan MATLAB');

legend('Python RK4','MATLAB RK4','Location','best');

%% 12. GRAFIK ERROR PERPINDAHAN

figure('Name','Error Perpindahan Rotor');

plot(t, errorX*1000, 'b-', 'LineWidth', 1.5);
hold on;

plot(t, errorY*1000, 'r--', 'LineWidth', 1.5);

grid on;
xlabel('Waktu (s)');
ylabel('Error Perpindahan (mm)');

title('Selisih Perpindahan Python dan MATLAB');

legend('Error X','Error Y','Location','best');

%% 13. MENYIMPAN HASIL VALIDASI

hasilValidasi = table( ...
    t, ...
    xPython, xMATLAB, errorX, ...
    yPython, yMATLAB, errorY, ...
    vxPython, vxMATLAB, errorVx, ...
    vyPython, vyMATLAB, errorVy, ...
    'VariableNames', { ...
    'Waktu_s', ...
    'X_Python_m', 'X_MATLAB_m', 'Error_X_m', ...
    'Y_Python_m', 'Y_MATLAB_m', 'Error_Y_m', ...
    'Vx_Python_ms', 'Vx_MATLAB_ms', 'Error_Vx_ms', ...
    'Vy_Python_ms', 'Vy_MATLAB_ms', 'Error_Vy_ms'});

outputFile = fullfile(projectDir, ...
    'hasil_simulasi', 'validasi_getaran_python_matlab.csv');

writetable(hasilValidasi, outputFile);

fprintf('\nHasil validasi berhasil disimpan:\n');
fprintf('%s\n', outputFile);

disp('VALIDASI GETARAN SELESAI');
