# A source-preserving Hellinger covariance flux with a plain risk remainder

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **HDF34**, version 1.
Status: exact auxiliary differential/flux inequality at a fixed original
height-bridge prior. Independent audit requested. The covariance-domain
and native rectangle integration remains a separate obligation.

## 1. Exact inherited identities and the sign choice

This note combines the ACTUAL power-height source action in
`challenge_hellinger_power_height_source_action.md`, frozen blob
`e4c6b27eb6437c15eac3222a37ea1e15f36af68d`, with MHD27,
`research/2026-11-17-morning-continuation/notes/joint_current_matrix_hellinger_covariance_divergence.md`,
blob `c2e0d07b80642e25a6ac6931f9572e9bb28002da`. Both complete sources
were read. The old signed Hessian identity and covariance-divergence
formula are not claimed as new.

The new narrow observation is a sign choice needed after the CURRENT
height-source completion: use the positive UPPER DEFICIT Lambda I-Abar,
rather than the positive coefficient Abar itself. This retains the
smaller native Fisher fraction instead of consuming more than it has.

## 2. Actual height source and fixed observation

At one original Q bridge and fixed fraction, let its two output densities
be a_i(y), from the same independent Gaussian with ACTUAL covariance 2C.
The actual latent matrix is lambda I<=A<=Lambda I. Define

    e=sqrt(a0 a1),       E=int e,
    T_i=e/(2a_i),
    A_i=E[A|Y,i],       Abar=(A0+A1)/2,       B=A1-A0,
    D=L^T grad_y,
    d=D log(a1/a0),     g=D log e,
    Kappa=L^T(2C)^(-1)L,
    I=(1/4)int e |d|^2.                                 (H1)

Keep the exact posterior-weighted birth S and inverse-height exponent
p>0 from the actual KW bridge. The prior's orthogonal/revelation and
initial-germ curvature is included as in the frozen source; it is not
replaced by a smooth Markov gradient. Put

    a_p=1/[8(2p+1)],       eta_p=1/[2(p+1)].             (H2)

Before the reference antiheat, its source-completed matrix identity is

    dot E >= Q a_p int e d^T Abar d
        +(Q/8)int e (div_D B+B g) dot d +eta_p S.        (H3)

All colour posteriors and coefficients in H3 come from the same actual
source law and same observation. The term S is not an unweighted birth.

## 3. The common score has a plain E bound

The Gaussian convolution formula gives

    D^2 log a_i=-Kappa+Cov_i(Gaussian score).

Thus D^2 log e>=-Kappa. Integration by parts yields exactly

    int e |g|^2=-int e tr(D^2 log e)<=tr(Kappa) E.       (H4)

On a positive covariance floor the Gaussian conditional-score moment
bounds give finite Fisher, including for arbitrary finite latent priors.
Compact cutoffs and Cauchy--Schwarz then justify the integration by parts;
no latent spatial second moment is required. This is MHD7, applied to
the current feature-weighted priors. It is stronger than estimating the
two individual conditional scores separately by risk-log moments.

The exact signed Hessian identity is also

    e(div_D B+B g)=div_D(e B),
    int e(div_D B+B g) dot d=-int e B:D^2 log(a1/a0).    (H5)

Neither equality supplies a sign by itself.

## 4. A positive deficit potential preserves the native Fisher fraction

Keep the latent prior, its current height values and matrix label A FIXED
while varying only the auxiliary Gaussian heat matrix C. Define the
matrix-valued function

    N(C)=int e(C,y)[Lambda I-Abar(C,y)]dy.              (H6)

It satisfies

    0<=N(C)<=(Lambda-lambda)E(C) I.                    (H7)

For matrix entries define partial^L_jk as differentiation of C in the
direction (L_j L_k^T+L_k L_j^T)/2; its heat generator is D_j D_k.
Set `Div_L N=sum_jk partial^L_jk N_jk`. MHD4 applied to
N=Lambda E I-M gives the exact identity

    Div_L N=int e [ (1/4)d^T(Lambda I-Abar)d
                                -(1/2)(div_D B) dot d ]. (H8)

Consequently

    (Q/8)int e(div_D B) dot d
       =-(Q/4)Div_L N
                  +(Q/16)int e d^T(Lambda I-Abar)d.    (H9)

The second term is nonnegative. In contrast, using M=int e Abar would
subtract Q/16 of the full Abar Fisher; the native coefficient a_p is
smaller than 1/16 when p>1/2. That direct substitution would incorrectly
spend a Fisher reserve that the current-height source has already used.

For the remaining common-score term, Young gives

    (1/8)g^T B d
       >=-(a_p/2)d^T Abar d
           -[1/(128 a_p)]g^T B Abar^(-1)B g.

Use ||B||<=Lambda-lambda, Abar>=lambda I, and H4. Substitution in H3
therefore proves

    dot E+(Q/4)Div_L N
      >= [lambda Q/(4(2p+1))]I +eta_p S
          +(Q/16)int e d^T(Lambda I-Abar)d
          -C_def Q tr(Kappa) E,                        (H10)

with the explicit valid constant

    C_def=(2p+1)(Lambda-lambda)^2/(16 lambda).           (H11)

If the actual reference heat matrix decreases by bQ L L^T, its exact
antiheat is -bQ I. For b<=lambda/[8(2p+1)] the conclusion is

    dot E+(Q/4)Div_L N
      >= [lambda Q/(8(2p+1))]I +eta_p S
          +(Q/16)int e d^T(Lambda I-Abar)d
          -C_def Q tr(Kappa) E.                        (H12)

This replaces the local risk-log remainder by a PLAIN risk remainder
PLUS an exact signed covariance divergence. The divergence is an actual
term, not a discarded favorable quantity. At singular height-source
atoms retain eta_p times the exact positive entropy increment, as in
the bounded-height BV source theorem. No time derivative of N is
asserted at those atoms or at a changing measurable matrix label.

## 5. Honest covariance-space integration and its adverse face

At a fixed source prior and physical map L, the matrix vector field
`T(C)=L N(C)L^T` on the positive covariance cone satisfies

    div_C T=Div_L N.                                    (H13)

This uses the Frobenius coordinates on symmetric matrices; both ordered
off-diagonal terms in H8 are retained. On a bounded Lipschitz covariance
domain Omega compactly inside the positive cone,

    int_Omega Div_L N dC=int_boundaryOmega T:n dS.       (H14)

For a strict Loewner interval C_-<C<C_+, the outward normal is negative
semidefinite on its lower face and positive semidefinite on its upper
face, except on negligible intersection strata. Since N>=0, the lower
flux is nonpositive and the upper flux nonnegative. Moving the divergence
in H12 to the adverse side thus gives a FAVORABLE lower face and an
ADVERSE upper face. Its magnitude is bounded by

    (Q/4)(Lambda-lambda)
          int_upper E(C) tr[L^T n(C)L]dS(C).            (H15)

This sign is the reverse of the coefficient-positive MHD potential.
It is the price of preserving the native source-completed Fisher.

## 6. Exact remaining kinetic obligation

The original clock varies its covariance in the current direction
L=D_r while its kinetic age/amplitude may vary the full Gramian. A
covariance-space divergence cannot be replaced by one scalar amplitude
derivative without proof. Likewise the actual bridge matrix A changes
along the physical source; differentiating N in that physical variable
would introduce terms not present in H8.

To exploit H12, one must choose a legal auxiliary covariance domain or
weight, retain H15, its normalization and moving-domain terms, and then
compare these with the SAME original coarse/fine/source/exit faces.
The original actual-height source is preserved throughout, but it does
not by itself control this upper covariance face. The plain-risk native
history is integrable under the already stated p>2 classifier hypotheses;
summability still does not prove strict domination of the coarse gain.

This is a new compatible local flux form of the existing mechanisms,
not a closed kinetic rectangle or a proof of the target.
