# Gamma residual endpoints: compact Hilbert factors and the surviving outer obstruction

Date: 22 November 2026. Author: /root/contact_envelope.
Identifier: **GEF35-contact**.
Status: proved coefficient-class statements and an exact native outer-source split. No Gamma-duration version of the full balanced-law construction is asserted here, and the authoritative target remains unresolved.

## 1. Exact coefficient question

Let b(w)=b(-w) be a constant mark-only row with

    0<eta<=b(w)<=M,       nu(dw)=|w|^(-d-sigma)dw,
    0<sigma<2.

Let p_t^b be its velocity density. Independently choose a Gamma duration S of shape k and mean h, so its Laplace transform is

    E exp(-s S)=(1+h s/k)^(-k).

Write

    E_(h,k)^b(w)=E p_S^b(w),
    q_(h,k)^b(w)=c+E_(h,k)^b(w)/(h |w|^(-d-sigma)), c>0.   (G1)

The endpoint is also the k-fold convolution of the mean-h/k resolvent when k is a positive integer. Its Fourier multiplier is

    (1+(h/k) psi_b(xi))^(-k),                          (G2)

where psi_b is the nonnegative characteristic exponent.

COL35, exact 2fe65b2d223cddbe7a7cf99210bc10fcca835cdc, proves the required constant-row upper kernel bound

    p_t^b(w)<=C t |w|^(-d-sigma),       w!=0.

Therefore G1 satisfies c<=q<=c+C, uniformly in h and in the row. Only E S=h is used for this upper bound. All receiving marks remain present.

FRA, exact 2f510031b18ab0f23d485fe1b806a6c45185c454, and its complete Hilbert extension HFA, exact c925537ab77f4b2a0c4c42ca44f89dcf37324e93, were read in full. Their relevant additional hypothesis is

    q(z,w)=<B(z),C(w)>_H,
    sup_z ||B(z)|| sup_w ||C(w)|| = R_H < infinity,       (G3)

with fixed increment factors and a structural bound R_H. Finite differentiability at each mark is not the same hypothesis.

## 2. A positive compact normalized-mark result

Fix R<infinity and an even smooth cutoff chi_R, equal to one on |w|<=R and zero on |w|>=2R, with values in [0,1]. Let

    m=floor(d/2)+1,       choose k>(d+m)/sigma.            (G4)

In normalized variables h=1, the isotropic lower floor gives psi_b(xi)>=c_eta |xi|^sigma. Formula G2 and Fourier inversion therefore give uniform bounds on every density derivative through order m:

    sup_b ||D^j E_(1,k)^b||_infinity<=C_(d,sigma,eta,k),
                                    0<=j<=m.            (G5)

The Fourier integrals are absolutely convergent because sigma*k>d+m. There is no differentiation of b.

Since m<d+sigma, the function |w|^(d+sigma) is C^m at zero. The compactly supported normalized residual profile

    F_b(w)=chi_R(w)|w|^(d+sigma)E_(1,k)^b(w)              (G6)

has a uniformly bounded H^m norm on a fixed torus containing its support. For clarity, extension by zero is smooth at the torus boundary because of the cutoff; the only nonintegral-power issue is at w=0, where m<d+sigma suffices.

Sobolev evaluation on H^m, m>d/2, supplies a bounded Hilbert factorization of F_b. Explicitly, use a real Fourier basis on that fixed torus, put the weighted Fourier coefficients of F_b in the state vector and the inversely weighted basis evaluations in the increment vector. The latter squared norm is bounded by a constant times

    sum_(n in Z^d) (1+|n|^2)^(-m)<infinity.

The real even subspace may be used. Define the evaluation feature to be zero outside the chosen symmetric fundamental box; the profile vanishes near its boundary, so this gives the original compactly supported function on the whole mark space, not a periodic repetition. Adding c as one constant coordinate proves a factorization of

    q_inner=c+chi_R E_(1,k)^b/nu                         (G7)

with R_H<=C_R,k. It is uniform over all admitted frozen rows and over arbitrary convex mixtures of them.

For general h, replace w by w/h^(1/sigma) and the frozen row by b(h^(1/sigma)w). Its bounds are unchanged. Thus

    q_inner(z,w)=c+chi_R(w/h^(1/sigma))
                  E_(h,k)^(b_z)(w)/(h nu(w))             (G8)

has the SAME structural factor bound C_R,k, with fixed increment factors allowed to depend on the globally fixed implementation h. There is no assertion for a state-dependent implementation h(z).

This is a genuine positive compact-core statement. The dependence on R cannot be removed merely by increasing k.

## 3. No global structural Hilbert factor bound, even after arbitrary fixed Gamma smoothing

Fix any positive integer k, h=1, and constants eta>0, epsilon>0. We construct frozen rows in [eta,eta+2epsilon] for which every factor bound in G3 diverges. The same argument also works at a fixed deterministic positive duration.

Let N=2^l and H_N be the N-by-N Walsh matrix. Choose N distinct nonopposite points omega_j in the annulus 1<|w|<2. Choose nonnegative even smooth bumps theta_j with disjoint supports in that annulus and its reflected copy, each at most one and equal to one near plus and minus omega_j. Define

    f_i(w)=epsilon sum_j (1+(H_N)_(ij))
                            theta_j(w)|w|^(-d-sigma).   (G9)

These are nonnegative compactly supported even densities. Their L1 and Linfinity norms are bounded structurally, uniformly in N, because the supports are disjoint and stay in a fixed annulus. Their derivatives need not have an N-independent bound, and none is used.

For a large R define the row

    b_i^R(w)=eta+epsilon sum_j(1+(H_N)_(ij))theta_j(w/R).

Its excess Levy density over the constant eta floor is exactly

    f_i^R(w)=R^(-d-sigma) f_i(w/R),
    lambda_i^R=int f_i^R=R^(-sigma)||f_i||_1.             (G10)

Its process is the sum of the isotropic eta-stable process and an independent finite compound Poisson process with this excess. Conditional on duration t, the density is

    p_t^(b_i^R)
       =exp(-lambda_i^R t) sum_(n>=0) t^n/n!
                                      [p_t^eta*(f_i^R)^(star n)]. (G11)

All terms are nonnegative. The following estimates justify both the series and the Gamma averaging.

### 3.1 The common term is rank one in the row index

For n=0, replacing exp(-lambda_i^R t) by one changes the scaled density R^(d+sigma)p_t(R omega_j) by at most

    C lambda_i^R t^2 |omega_j|^(-d-sigma).

This follows directly from COL's upper bound on p_t^eta and 1-exp(-a)<=a. Its Gamma average tends to zero since E S^2<infinity.

The unmodified n=0 term is independent of i. It need not have a limiting tail constant for the argument below. Its normalized value

    a_j^R=c+R^(d+sigma) E p_S^eta(R omega_j)/nu(omega_j)
                       +epsilon

is bounded uniformly by c+C+epsilon, again because E S=1.

### 3.2 The one-excess-jump term retains the Walsh entries

Stable scaling gives exactly

    R^(d+sigma) [p_t^eta*f_i^R](R omega)
                       =[p_(t/R^sigma)^eta*f_i](omega). (G12)

For every fixed t>0 this tends to f_i(omega), by the approximate identity property of the stable floor and continuity of f_i. Its absolute value is at most ||f_i||_infinity. Therefore dominated convergence against t times the Gamma density, and the factor exp(-lambda_i^R t), show that the scaled one-jump term tends to

    (E S) f_i(omega)=f_i(omega).

No estimate of an original mark derivative is used.

### 3.3 Every multiple-excess term vanishes at this normalization

For n>=2, scaling and convolution contraction give

    R^(d+sigma)[p_t^eta*(f_i^R)^(star n)](R omega)
       <=R^(-(n-1)sigma)
                         ||f_i||_infinity ||f_i||_1^(n-1). (G13)

Summing t^n/n! for n>=2 bounds their complete contribution by

    C R^(-sigma) t^2 exp(C t/R^sigma).

For all sufficiently large R, its Gamma expectation is finite and tends to zero; the Gamma law has a fixed positive exponential-moment radius. This is a relative density estimate at the actual distant marks, not merely a small total-variation error.

Combining G10--13, at the N selected marks,

    q_(1,k)^(b_i^R)(R omega_j)
          =a_j^R+epsilon(H_N)_(ij)+o_R(1),             (G14)

with the error tending to zero uniformly over this finite matrix.

Choose R so the maximum error is at most epsilon/2. If G14 had any Hilbert factorization with norm product R_H, its N-by-N sampled matrix A would obey ||A||_*<=N R_H. On the other hand, the common column vector has nuclear norm at most C N, the Walsh matrix has nuclear norm N sqrt(N), and the error matrix has nuclear norm at most N^(3/2) times its maximum entry. Hence

    R_H >=(epsilon/2)sqrt(N)-C.                        (G15)

The argument also applies to almost-everywhere factors: use small neighborhoods of the selected marks where G14 remains valid, then choose good representatives, or average those factors over such neighborhoods. The density terms are continuous at these nonzero marks even when k is small; here this follows already from the smooth finite excess and the constant stable density, with a separate small-time tail bound away from zero. Alternatively choose k as large as G4, which is the proposed smoothing regime and suffices for the obstruction.

Thus no fixed Gamma shape, and no arbitrarily high but fixed finite derivative order, supplies a global structural HFA/FRA bound over the full frozen-row class. The surviving one-large-jump density retains independent full-amplitude mark information. This is a coefficient-family obstruction, not a native PDE counterexample, and not a claim that a particular selected native row must realize the Walsh matrix.

## 4. Exact outer-mark action and the unpaid uncolored source

With the compact split G8, write

    q_outer=(1-chi_R(w/h^(1/sigma)))
                      E_(h,k)^(b_z)(w)/(h nu(w)) >=0.

The actual outer jump measure has rate

    int q_outer nu <=C/(h R^sigma).                    (G16)

Suppose an actual source occupation n has a common exact native classifier X in [0,1], and its full receiving variation satisfies

    D_X=int n(dz)int |X(z+w)-X(z)|nu(dw)<=C alpha.

The full row upper bound gives the genuinely source-paid estimate

    int n int q_outer |Delta_w X|nu <=C D_X,
    int n int q_outer |Delta_w X|^2nu <=C D_X.           (G17)

More precisely, the outer adjoint commutator is a finite signed measure with exact test identity

    <L_outer^*(X n)-X L_outer^*n,phi>
       =int n(dz)int q_outer(z,w)
                [X(z)-X(z+w)]phi(z+w)nu(dw).

Consequently

    ||L_outer^*(X n)-X L_outer^*n||_TV <=C D_X.          (G18)

This estimate retains every actual outer receiver, and is independent of h and R. It is useful information about the ORIGINAL native feature, not a substitution of a refitted posterior.

By contrast, dropping the outer generator from the uncolored forward equation creates the entire source L_outer^*n. Its elementary total-variation bound is only

    ||L_outer^*n||_TV <= C ||n||/(h R^sigma),             (G19)

and G17--18 do not bound that source by D_X. A state-dependent outer jump can transport mass without changing the native classifier at all. Thus the compact-core HFA theorem cannot simply be applied to the original n after citing G17. Its uncolored source, or a full same-carrier entropy treatment of it, remains to be paid.

Taking R of order h^(-1/sigma) makes G19 structurally bounded, but then the compact factor bound C_R,k is not uniform in h; G15 explains why a generic global bound cannot repair that loss. The same distinction persists if physical outer marks are treated as genuine killing at a bounded velocity box: only marks outside that physical box become a bounded killing rate, while the normalized mark range inside it still grows as h tends to zero.

## 5. Scope and continuation

The exact positive result is G8. The exact negative result is G15. The exact native outer payment is G18, with G19 retained.

The balanced-law Gamma-duration construction and its source ledger are separate implementation obligations. Even if those are proved, fixed Gamma smoothing alone does not place the unrestricted effective row in FRA/HFA's structural class. A useful continuation would have to control the literal uncolored outer source or its signed entropy current using the original native data, rather than discarding it because its feature commutator is small.
\nVersion record: the predecessor f8e5f18649a939112492cc251a6981fdd742fa9c is preserved in versions/contact_gamma_endpoint_f8e5f186.md. This clarification only specifies the zero extension of the Fourier evaluation feature outside its fundamental box.\n