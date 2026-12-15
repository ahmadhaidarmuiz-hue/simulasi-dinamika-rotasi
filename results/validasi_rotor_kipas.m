
%% =========================================================
% VALIDASI NUMERIK PYTHON DAN MATLAB
% DINAMIKA ROTOR KIPAS ANGIN
% Metode: Runge-Kutta Orde 4 (RK4)
% ==========================================================

clear;
clc;
close all;

%% 1. PARAMETER MODEL

J  = 1.2e-4;       % Momen inersia (kg.m^2)
B  = 1.0e-4;       % Koefisien redaman (N.m.s/rad)
kL = 7.68e-7;      % Koefisien aerodinamis (N.m.s^2/rad^2)

n0 = 10500;                         % Kecepatan awal (RPM)
omega0 = n0 * 2*pi/60;             % rad/s
theta0 = 0;                         % rad

%% 2. MEMBACA DATA PYTHON

projectDir = fileparts(mfilename('fullpath'));

dataFile = fullfile(projectDir, ...
    'hasil_simulasi', 'data_rotasi.csv');

if ~isfile(dataFile)
    error('data_rotasi.csv tidak ditemukan di folder hasil_simulasi.');
end

dataPython = readmatrix(dataFile, 'NumHeaderLines', 1);

t = dataPython(:,1);
omegaPython = dataPython(:,2);
thetaPython = dataPython(:,4);

N = length(t);

%% 3. INISIALISASI MATLAB

y = zeros(2,N);

% y(1) = kecepatan sudut
% y(2) = posisi sudut

y(:,1) = [omega0; theta0];

%% 4. PERSAMAAN DIFERENSIAL

f = @(y) [
    (-B*y(1) - kL*y(1)^2)/J;
    y(1)
];

%% 5. METODE RUNGE-KUTTA ORDE 4

for i = 1:N-1

    h = t(i+1) - t(i);

    k1 = f(y(:,i));

    k2 = f(y(:,i) + 0.5*h*k1);

    k3 = f(y(:,i) + 0.5*h*k2);

    k4 = f(y(:,i) + h*k3);

    y(:,i+1) = y(:,i) + ...
        (h/6)*(k1 + 2*k2 + 2*k3 + k4);

end

omegaMATLAB = y(1,:)';
thetaMATLAB = y(2,:)';

%% 6. PERHITUNGAN ERROR

errorOmega = omegaMATLAB - omegaPython;
errorTheta = thetaMATLAB - thetaPython;

RMSE_omega = sqrt(mean(errorOmega.^2));
MaxError_omega = max(abs(errorOmega));

RMSE_theta = sqrt(mean(errorTheta.^2));
MaxError_theta = max(abs(errorTheta));

%% 7. MENAMPILKAN HASIL

fprintf('\n============================================\n');
fprintf('       VALIDASI PYTHON DAN MATLAB\n');
fprintf('============================================\n');

fprintf('Jumlah data          : %d\n', N);
fprintf('Waktu simulasi       : %.4f s\n', t(end));

fprintf('\nKECEPATAN SUDUT\n');
fprintf('RMSE                 : %.12e rad/s\n', RMSE_omega);
fprintf('Galat maksimum       : %.12e rad/s\n', MaxError_omega);

fprintf('\nPOSISI SUDUT\n');
fprintf('RMSE                 : %.12e rad\n', RMSE_theta);
fprintf('Galat maksimum       : %.12e rad\n', MaxError_theta);

fprintf('\n============================================\n');

%% 8. GRAFIK PERBANDINGAN KECEPATAN SUDUT

figure('Name','Validasi Kecepatan Sudut');

plot(t, omegaPython, 'b-', 'LineWidth', 1.8);
hold on;

plot(t, omegaMATLAB, 'r--', 'LineWidth', 1.8);

grid on;
xlabel('Waktu (s)');
ylabel('Kecepatan Sudut (rad/s)');
title('Perbandingan Hasil Python dan MATLAB');

legend('Python RK4','MATLAB RK4','Location','best');

%% 9. GRAFIK ERROR KECEPATAN SUDUT

figure('Name','Error Kecepatan Sudut');

plot(t, errorOmega, 'k-', 'LineWidth', 1.5);

grid on;
xlabel('Waktu (s)');
ylabel('Error (rad/s)');
title('Selisih Kecepatan Sudut Python dan MATLAB');

%% 10. MENYIMPAN HASIL VALIDASI

hasilValidasi = table( ...
    t, omegaPython, omegaMATLAB, errorOmega, ...
    thetaPython, thetaMATLAB, errorTheta, ...
    'VariableNames', { ...
    'Waktu_s', ...
    'Omega_Python_rad_s', ...
    'Omega_MATLAB_rad_s', ...
    'Error_Omega_rad_s', ...
    'Theta_Python_rad', ...
    'Theta_MATLAB_rad', ...
    'Error_Theta_rad'});

outputFile = fullfile(projectDir, ...
    'hasil_simulasi', 'validasi_python_matlab.csv');

writetable(hasilValidasi, outputFile);

fprintf('\nFile hasil validasi berhasil disimpan:\n');
fprintf('%s\n', outputFile);

disp('VALIDASI SELESAI');
