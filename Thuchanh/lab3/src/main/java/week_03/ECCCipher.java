
package week_03;

import java.security.KeyFactory;
import java.security.KeyPair;
import java.security.KeyPairGenerator;
import java.security.PrivateKey;
import java.security.PublicKey;
import java.security.spec.ECGenParameterSpec;
import java.security.spec.PKCS8EncodedKeySpec;
import java.security.spec.X509EncodedKeySpec;
import javax.crypto.KeyAgreement;

/**
 * ECC kiểu ECIES:
 * ECDH + HKDF-SHA256 + AES-256-GCM.
 */
public final class ECCCipher {

    private static final byte[] INFO =
            CryptoSupport.utf8("LAB3-ECC-AESGCM");

    private static final int EPH = 91;

    private PublicKey publicKey;
    private PrivateKey privateKey;

    private static KeyPair newPair() throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("EC");
        gen.initialize(new ECGenParameterSpec("secp256r1"));
        return gen.generateKeyPair();
    }

    // Tạo cặp khóa ECC
    public void generateKeys() throws Exception {
        KeyPair p = newPair();
        publicKey = p.getPublic();
        privateKey = p.getPrivate();
    }

    // Mã hóa
    public String encrypt(String plaintext) throws Exception {

        if (publicKey == null) {
            throw new IllegalStateException(
                    "Chưa có khóa: bấm Generate Keys hoặc Load Keys."
            );
        }

        // Tạo cặp khóa tạm
        KeyPair eph = newPair();

        // Thực hiện trao đổi khóa ECDH
        KeyAgreement ka = KeyAgreement.getInstance("ECDH");
        ka.init(eph.getPrivate());
        ka.doPhase(publicKey, true);

        // Sinh Salt và Nonce
        byte[] salt = CryptoSupport.randomBytes(16);
        byte[] nonce = CryptoSupport.randomBytes(12);

        // Sinh khóa AES từ bí mật chung
        byte[] aesKey = CryptoSupport.hkdf(
                ka.generateSecret(), salt, INFO
        );

        // Mã hóa AES-GCM
        byte[] data = CryptoSupport.gcmEncrypt(
                aesKey, nonce, CryptoSupport.utf8(plaintext)
        );

        // Ghép dữ liệu và chuyển Base64
        return CryptoSupport.b64(
                CryptoSupport.concat(
                        eph.getPublic().getEncoded(),
                        salt,
                        nonce,
                        data
                )
        );
    }

    // Giải mã
    public String decrypt(String ciphertext) throws Exception {

        if (privateKey == null) {
            throw new IllegalStateException("Chưa có khóa riêng.");
        }

        byte[] all = CryptoSupport.unb64(ciphertext);

        if (all.length < EPH + 28 + 16) {
            throw new IllegalArgumentException("Ciphertext không hợp lệ.");
        }

        PublicKey eph = KeyFactory.getInstance("EC")
                .generatePublic(
                        new X509EncodedKeySpec(
                                CryptoSupport.slice(all, 0, EPH)
                        )
                );

        byte[] salt = CryptoSupport.slice(all, EPH, EPH + 16);

        byte[] nonce = CryptoSupport.slice(
                all, EPH + 16, EPH + 28
        );

        byte[] data = CryptoSupport.slice(
                all, EPH + 28, all.length
        );

        // Thực hiện ECDH
        KeyAgreement ka = KeyAgreement.getInstance("ECDH");
        ka.init(privateKey);
        ka.doPhase(eph, true);

        // Tạo lại khóa AES
        byte[] aesKey = CryptoSupport.hkdf(
                ka.generateSecret(), salt, INFO
        );

        // Giải mã AES-GCM
        return CryptoSupport.text(
                CryptoSupport.gcmDecrypt(aesKey, nonce, data)
        );
    }

    // Lấy Public Key dạng Base64
    public String getPublicKeyBase64() {
        return publicKey == null
                ? ""
                : CryptoSupport.b64(publicKey.getEncoded());
    }

    // Lấy Private Key dạng Base64
    public String getPrivateKeyBase64() {
        return privateKey == null
                ? ""
                : CryptoSupport.b64(privateKey.getEncoded());
    }

    // Nạp khóa từ Base64
    public void loadKeys(
            String publicB64,
            String privateB64
    ) throws Exception {

        KeyFactory kf = KeyFactory.getInstance("EC");

        publicKey = kf.generatePublic(
                new X509EncodedKeySpec(
                        CryptoSupport.unb64(publicB64)
                )
        );

        privateKey = privateB64.isBlank()
                ? null
                : kf.generatePrivate(
                        new PKCS8EncodedKeySpec(
                                CryptoSupport.unb64(privateB64)
                        )
                );
    }
}
