# A genuine joint phase carrier with small packing dimension and full local Assouad dimension

**Exact inputs.** MPD29 v1 ce4d61893ddbda1ecb37821bcd46b715923cd9a5 (review 698f6aa8f634a2965af1a021aae3bf74b5703e6b) and LVC29 v1 c95a619e834cacec42042ac15f4505fac8e18587 (review 42f7a9a53d82c38252f3303a9c393a7f9269c615). This is a compatibility addendum to the VHC29 and MPD29 audits.

Fix \(d,\sigma\) and \((\sigma-1)_+<D_0<1\). Use the original velocity-dependent periodic even row in LVC29. Its lower ellipticity constant is a fixed positive number chosen for this \(D_0\). LVC constructs actual conservative kinetic laws and a fixed Borel set \(B\subset\mathbb R^d\) of packing dimension at most \(dD_0\) with \(E\int_0^H1_{\{V_t\notin B\}}dt=0\) for every finite \(H\). For any one of these actual laws Fubini gives \(\Pr(V_t\in B)=1\) at Lebesgue-almost every positive deterministic \(t\). The exceptional time set can depend on the law. Put \(S=\mathbb R^d_x\times B\), a single Borel full-phase carrier for those marginals.

In the kinetic metric a radius-\(r\) ball is a product with spatial radius \(r^{1+\sigma}\) and velocity radius \(r\). A bounded spatial cube therefore costs \(O(r^{-d(1+\sigma)})\) cells at that resolution. Cover \(B\) by the countably many bounded pieces of the prefix-count argument in LVC29, whose upper box dimension can be taken arbitrarily close to \(dD_0\) from above. Alternatively use the definition of packing dimension by countable upper box covers. Cover the product of each piece and each bounded spatial cube by the product of those respective covers. Countable stability gives
\[
       \dim_{\rm P}^{d_K} S\le d(1+\sigma)+dD_0< d(2+\sigma).
\]
This uses only the upper packing estimate for the velocity coordinate. It does not assume independent position and velocity.

At every one of the preceding deterministic times the actual joint terminal law gives \(S\) full mass. MPD29 applies at that same time to this same genuine kinetic law. Thus every positive-mass Borel subset \(E\subset S\) has vanishing upper dyadic frequency of fixed-relative-size holes near almost every one of its own points, and has full ambient kinetic Assouad dimension \(d(2+\sigma)\) in each neighborhood of such a point. Its packing dimension is still at most the preceding strict upper bound. Compact positive-mass subsets follow by inner regularity of the joint law. Applying the nonkinetic MPD assertion to \(V\) itself also gives the analogous hereditary full local Assouad dimension \(d\) for positive-mass velocity subsets of \(B\).

This shows directly on an admissible original row that the exact terminal hole budget and its mean-porosity consequence coexist with a strictly lower-dimensional joint packing carrier. The deterministic-time conclusion for the LVC carrier holds at almost every positive time. MPD's intrinsic terminal law statement itself holds at every fixed positive time.
