# Conditional current self-absorption and an exact edge-weight obstruction

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **SCA**, version 1.
Status: exact conditional absorption algebra and an exact one-edge
obstruction to a proposed sharp coefficient shortcut. No native
full-current closure is claimed. Independent audit requested.

A large structural constant in DSF is not by itself fatal: the positive
kernel potential contains the NEGATIVE of the same complete physical
current, so it can be moved to the left. The required channel and weight
matching remains essential. Conversely, the strict scalar covariance
contraction alone cannot supply that matching at a jump edge.

## 1. When the complete current really equals minus the kernel action

Use RQB's one symmetric translation channel L, unweighted output
integration, and the SAME common likelihood K_z(y), with latent
coefficient q_z fixed during that channel. For translation likelihoods
the complete frozen physical reverse current is

    C_phys=2 int m Lu-int v Gamma_Lu=-P,
    P=int mu(dz)int q_z |I-u(y)|^2 L K_z(y)dy.       (SCA1)

The equality follows either from the complete moment derivatives
partial_t p=L v, partial_t n=L w, or by moving L onto K_z before
integrating. Parent coefficients remain at their actual latent parent;
both incoming and outgoing terms and the full negative physical square
are included. This identity is not a covariance-only statement.

For nonconvolution likelihoods, a terminal output factor, a ground
transform, or a different physical channel, SCA1 must first be proved
with its exact commutators. It is not inferred just from notation.

## 2. Conditional feedback absorption without a small contrast constant

Suppose, for THIS same channel and same posterior, the following three
facts have actually been established:

    C_phys<=-(1/2)partial_a J_q-d D+A E,      d>0,A>=0,
    E<=P+B+C_0 R,                           B>=0,
    C_phys=-P.                                      (SCA2)

Here E is a nonnegative risk-weighted kernel score, D a retained
nonnegative physical square, B the available lower-reference face,
and R the SAME observation risk. The first inequality may come from
RQB+DSF after an allowed fraction of D is spent. The second is the
matched half-reference comparison; it cannot be a comparison for a
different output shift or another posterior.

Substituting the last two statements into the first gives EXACTLY

    (1+A)C_phys
      <=-(1/2)partial_a J_q-d D+A B+A C_0 R,

    C_phys-B
      <=-[ (1/2)partial_a J_q+d D+B ]/(1+A)
                                    +A C_0 R/(1+A). (SCA3)

No condition A<1 is needed. The original complete kernel potential
contains P=-C_phys, so a large structural coefficient can be moved to
the left. A positive fraction of the lower face and of the explicitly
retained physical square survives for every finite A.

This is a conditional algebraic result, not an assertion that the
three hypotheses hold simultaneously for IRA. In particular an
independent terminal-ground reaction remains if it was outside
C_phys-B. The auxiliary derivative partial_a J_q also has to be
integrated in its genuine amplitude direction with all endpoints.
No full-mark diagonal is supplied by SCA3.

One sufficient pointwise premise for the score comparison in SCA2 is

    q_z Gamma_L sqrt(K_z)/K_z
             <=q_z L K_z/K_z+B_z+C_0,
    B=E_N[|I-u|^2 B_z].                              (SCA4)

The factor q in this display must be included in E, or else its exact
ellipticity conversion must be carried into A. The product identity
L K=2sqrt(K)L sqrt(K)+Gamma_Lsqrt(K) explains the comparison, provided
the relevant half-kernel supersolution is actually established.

## 3. A sharp one-edge check of the scalar theta shortcut

DSF's true scalar fact is

    c^2<=theta^2 b s,
    c=Cov(I,q|y), b=E[q|y], s=E[q(I-u)^2|y],
    theta=(Lambda-lambda)/(Lambda+lambda)<1.          (SCA5)

It does NOT imply the desired edge-matched score inequality by
itself. Here is an exact two-output edge calculation. At outputs
y_0,y_1 take the unnormalized colored likelihood masses

                 y_0        y_1
    color 0       1         1+delta
    color 1       epsilon   epsilon,

and let q=lambda on color 0 and q=Lambda on color 1. All entries are
positive. A common overall normalization changes none of the ratios
below. Let p_j be the total, u_j the posterior of color 1,
v_j=lambda p_(0,j)+Lambda p_(1,j), and c_j=(Lambda-lambda)u_j(1-u_j).

For the symmetric directed pair of this one edge define

    H_e=(c_0+c_1)(p_1-p_0)(u_1-u_0),
    D_e=(v_0+v_1)(u_1-u_0)^2,
    E_e=lambda(u_0^2+u_1^2)[sqrt(1+delta)-1]^2.       (SCA6)

E_e is the SAME q-weighted bit-loss kernel Hellinger score on this
edge. The rare-color likelihood has identical values at the two
endpoints, so its contribution is exactly zero. H_e is precisely
the symmetrized density cross, not an arbitrary scalar covariance.

As epsilon and delta decrease to zero, the exact rational formulas
give

    H_e=-2(Lambda-lambda)epsilon^2 delta^2[1+o(1)],
    D_e=2lambda epsilon^2 delta^2[1+o(1)],
    E_e=(lambda/2)epsilon^2 delta^2[1+o(1)],
    |H_e|/sqrt(D_e E_e)->2(Lambda-lambda)/lambda.      (SCA7)

Meanwhile SCA5 holds at BOTH outputs with its exact theta<1. Thus
there is no edgewise estimate |H_e|<=C theta sqrt(D_e E_e) with a
universal numerical C independent of ellipticity contrast. The
ratio in SCA7 is unbounded while theta stays below one. Even a
candidate fixed-coefficient absorption by D_e/2+E_e fails at this
edge when 4(Lambda-lambda)/(3lambda)>1 and the small parameters are
chosen sufficiently small.

The example can be embedded in two evaluations of ONE common even
positive radial kernel. Place the rare latent point at the midpoint
of y_0,y_1, so its two kernel values agree, and place the majority
point off center. Scale the two positive prior masses to produce
the displayed colored endpoint masses. Taking the output points
close makes delta arbitrarily small. The same construction works
at two evaluations of a stable kernel or a positive K_a kernel.
An even terminal factor with equal endpoint values does not change
the edge ratios.

This is an EDGE obstruction to the scalar-to-kernel-score inference.
It is not an integrated stable-current counterexample, an actual
native law, or a counterexample to SCA3. Other marks, the complete
lower face, the auxiliary derivative, or an integrated geometric
identity may provide further payment. In particular the example
does not authorize deleting the derivative partial_a J_q.

## 4. Exact remaining IRA matching requirements

RQB differentiates a common auxiliary translation semigroup acting
on all output moments. In IRA, a physical velocity mark shifts the
raw focal location by tau w, whereas the kernel identity used in
RKP/RHP changes reference variables to keep W and F fixed. In that
identity k(W) is fixed and the full action falls on g(v)K_a(W-v).
An OUTPUT translation of the IRA likelihood generally shifts k as
well. These are different operations until their exact commutators
are written and paid.

Likewise a marked physical row has q_w depending on w. The individual
RQB derivative for q_w is along its own L_w; differentiating J_(q_w)
under one common stable amplitude acts on every mark. Neither the
bounded coefficient range nor SCA5 identifies the resulting infinite
sum with a single derivative. SCA3 can be used only after that
diagonal, all ground/output terms, and the amplitude endpoints are
matched. Reusing a physical square already spent in RKR's retained
core would also change the coefficient d and must be accounted for.

The positive conclusion is therefore precise: large contrast alone
does not invalidate feedback absorption, while the scalar theta
does not by itself solve endpoint matching. The remaining work is
an actual channel/weight/mark identity, not a choice of a smaller
unspecified constant.

Exact dependencies: RQB `cca0809e068ad19cc8c37c98636bd783d3a1f98a`;
DSF v2 `00d40e38cb1534fef2fff3cb541ab753c6ab2b76`;
RHP `c20cfd466465cf2bb12bb6f939a0df2a41602ab0`;
RKP `d2e192bdf1acc218c770f314434f07260a7b53a8`.

Provenance: /root requested the sharp final matched-current check.
The feedback absorption and edge calculation were derived here.
The exact SCA5 contraction was independently derived here and by
/root/covariance_gate. No target resolution is claimed.
