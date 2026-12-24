[y, Fs] = audioread('Desktop/images_thru_radio/output.wav');

if size(y, 2) > 1
    y = mean(y, 2);
end

spectrogram(y, hamming(256), 128, 256, Fs, 'yaxis');
title('Spectrogram of Audio File');
colorbar;
