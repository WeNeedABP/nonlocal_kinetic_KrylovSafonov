# A static bad flag and the original-law Shannon history gate

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **SDS31**, version 1.
Status: complete proposed face/current reconciliation; independent audit
requested. The integrated spatial-current sign remains unproved.

The fold and own-branch stops in NUS/UAS are unnecessary for their
fine entropy faces. A bad source can instead be deleted only inside
the static observation estimate. The original populations continue
through that source. The resulting full-stable Shannon current has
only the original box and the one fixed velocity receiver required
for the raw spatial decoder. No native fold/branch receiving measure
appears in this law.

This is NOT a new classifier mechanism. HGF27 already reconciles the
ordinary CPB fidelity, a shrinking near-bit level, and the sharp
modulus without a new gray killing rule, crediting PFF/BGR. The present
contribution is its full-stable true-Shannon bad-flag estimate and its
combination with the exact NUS/UAS current and weak material tests.

## 1. Frozen inputs and the actual law

The exact inputs are:

- CPB v2, `research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`;
- HGF27 v1, `research/2026-11-17-morning-continuation/notes/joint_current_homogeneous_binary_fine_faces_without_new_gray_killing.md`,
  blob `15856c3b104f00bd29926dd7fe3ce26d971e369d`;
- SFC31 v2, `fd11b574902e2ad5e14f024ed8f0aa09d5845363`;
- RSD31 v2, `7b16e55cb77dec90364c72eb79e4cc06d76b359c`;
- FSO31 v3, `886f185b8dce8a461e410146edb7e2fae466f03c`;
- NUS31 v1, `2278621ded344fc5c70cff66594ce163b0b58183`;
- UAS31 v2, `08a1a8bfff8b737f793099c2e2a567273f37dae7`.

All these exact sources were read; their mathematical claims are used
only at their stated original-law scope.

Use the common CPB/NFC physical row q, with `q_0<=q<=q_1` and
`q(t,z,w)=q(t,z,-w)`, and the immutable original bit I. Stop only at

    rho_(j,M)=tau_j wedge inf{t:|V_t|>=M}.                    (SDS1)

Here tau_j is the original true classical box exit. Literal receivers
are retained and simultaneous exits count once. No threshold involving
the field, bit error, posterior, or observation age is part of SDS1.
Write mu_i(t) for the live tagged subprobabilities. They are simply
restrictions of the original law; no conditioning or refitted prior
is used. For fixed M, the live sources lie in a fixed phase compact.
For large M, each tag retains a fixed positive mass on the strip.

Let `f_j=clip_[0,1] W_j`. CPB gives, uniformly in deterministic t,

    sum_i integral |f_j(t,z)-i| dmu_i(t,z)
                                  <=C_H alpha+o_j(1),
    integral sum_i integral |g(t,x)-i| dmu_i(t,z)dt
                                  <=C_M alpha+o_j(1),       (SDS2)

where g is RSD's one raw-averaged and post-clipped spatial decoder.
The first estimate follows by restricting CPB's nonnegative ordinary
fidelity integral to the live event; the second restricts RSD's
original curvature/fidelity work. Neither estimate requires a new
stopping argument. The classical limit is always first, at fixed
alpha, M, and all observation parameters.

## 2. Static near-bit populations, with no physical deletion

For `L>1`, `alpha L<=1/8`, declare a source of tag i good when

                         |f_j(t,z)-i|<=alpha L.

By deterministic-time Markov inequality, its bad source mass is

                         b_j(t)<=C_H/L+o_j(1)/(alpha L).    (SDS3)

At a good tag-0 source, the raw value satisfies `W_j<=alpha L`;
at a good tag-1 source it satisfies `W_j>=1-alpha L`. Raw overshoots
outside [0,1] only strengthen these one-sided statements. The exact
sharp same-time modulus therefore gives, after the fixed-alpha
classical passage, the opposite-source separation

                         d(z_0,z_1)>=exp(-4L-C_s).          (SDS4)

For finite sufficiently large j, half the right side is valid.

The same conclusion can be recovered directly from SFC's nonnegative
source-absorbed fold F. Freeze F at its literal original exit. Its
supermartingale property gives `E F_(t wedge tau_j)<=C_H alpha+o_j(1)`
at every deterministic time. Restriction to SDS1's live event and
Markov give mass `{F>=alpha L}<=C_H/L+o_j(1)/(alpha L)`. The additional
own-branch bad event has mass at most `2E|f-I|=O(alpha)+o_j(1)`.
On the remaining sources SFC's raw one-sided inequalities give SDS4.
This verifies the fold-based route without using its maximal stopping
inequality. The fidelity-only version SDS3 is slightly sharper and
needs no auxiliary F in the face statement.

In both versions the discarded population is ONLY an analytical part
of a static output estimate. It stays in mu_i, its actual future is
unchanged, and it creates no source, sink, or receiving measure.

## 3. Full-stable observation and the bad-flag entropy estimate

For `r=T-t`, use the exact full stable observer of FSO:

    P_i(t,y)=integral K_r(y-Xi_r z)dmu_i(t,z),
    P=P_0+P_1,  u=P_1/P,  m(t)=integral P,
    E(t,r)=integral P H(u)dy.                              (SDS5)

Here `H(u)=-u log u-(1-u)log(1-u)` and `Xi_r(x,v)=(x+rv,v)`.
The observer is independent; all physical marks remain original.

Fix ANY `K>0` and `0<beta<sigma`, and put

    L=(K/16)log(1/alpha),
    r_f=alpha^(sigma K),  R_alpha=alpha^(-K/2).             (SDS6)

Two opposite good sources producing the same output with both
standardized observer noises of norm at most R_alpha would satisfy

    d(z_0,z_1)<=C r_f^(1/sigma)R_alpha=C alpha^(K/2).

This contradicts SDS4, whose lower bound is `c alpha^(K/4)`, for
small alpha and then sufficiently large classical j. Thus the two
good central output populations are disjoint. The full stable
standardized noise has beta-moment, so its tail mass is at most
`C alpha^(beta K/2)`.

Under the normalized live source-plus-observer experiment, let B=1
mean either a bad native source or noncentral observer noise. Its
unnormalized mass is bounded by

    d_alpha=C_(H,K)/log(1/alpha)+C alpha^(beta K/2),          (SDS7)

after the fixed-alpha classical passage. The fold-based version adds
the harmless `C alpha`. On B=0, the original bit is determined by
the output, since the two central populations are disjoint. The
binary entropy chain rule consequently gives

    H(I|Y)<=H(B|Y)+P(B=1)H(I|Y,B=1)
           <=H(P(B=1))+P(B=1)log 2.

Multiplying by m(t), which stays bounded above and below, proves

    E(T-r_f,r_f)
       <=m(t)H(d_alpha/m(t))+d_alpha log 2+o_j(1)
       <=C d_alpha log(e/d_alpha)+o_j(1).                    (SDS8)

In the first line one uses alpha small enough that
`d_alpha/m(t)<1/2`, and monotonicity in the bad mass below one half.
The estimate is uniform over the fixed horizon interval. In particular
the true entropy fine face is

                   O_K(log log(1/alpha)/log(1/alpha))+o_j(1),

and vanishes at every positive polynomial floor. No physical path is
killed by B, and no entropy receipt for B is introduced.

## 4. Exact unweighted current and the only genuine receipts

Define N_i, N, the paired coefficient covariance X_log, the physical
KL production D_q, and the copy production D_copy exactly as NUS5,
now on the law SDS1. The same original population identity gives

    dE(t,T-t)=[X_log+D_q-D_copy]dt-dR_rec^T,
    0<=D_copy<=D_q/8.                                     (SDS9)

The actual current has no h feature, label noise, padding, native
source allocation, or fold/branch receiver. At a true removal atom
R_rec is its genuine finite entropy secant. The post-removal
populations retain positive tagged mass, so NUS's logarithmic
receiving estimate and actual overshoot tail apply. Horizon-first
integration gives

    integral_J R_rec^T dT<=C_J(1+log(2+M))M^(-sigma)+o_j(1).
                                                               (SDS10)

This includes the literal fixed-velocity overshoot and counts a
simultaneous classical box exit once. Any remaining original box
term vanishes in the prescribed classical passage. There is no
native removal term of order `1/log(1/alpha)`.

At a fixed positive coarse age, the original tight tagged core and
strict positivity of K give a positive entropy gap, independent of
alpha and a subsequently larger M. The selected good base for the
material tests may lie in a fixed early interval; the same tight-core
argument applies there.

## 5. Spatial replacement and available actual material tests

Replacing only I by g in the paired covariance, while retaining the
immutable posterior u and D_q, gives exactly NUS's full-mark estimate

    integral_J integral |X_log-X_log^g|dt dT
             <=C_M alpha[1+log(H_0/r_f)]^2+o_j(1).          (SDS11)

Its proof uses each population's relative kernel derivatives and
global logarithmic growth, followed by SDS2 and horizon Fubini.
Neither a mark cutoff nor a source reserve is consumed.

For matching unnoised logarithmic material tests, NUT with h=1
and NUS20 applies on SDS1 with only the fixed-M receiving payment;
the native fold/branch probability term is absent. Choose
`sigma K B_0<1`, where `B_0=2d+2d/sigma+2sigma+3`, if those
particular tests are needed. SDS8 permits every such K.

Optionally use UAS31 v2's positive adaptive risk
`delta(r)=epsilon(r/H_0)^kappa`, `0<kappa<1`. Its common noisy-logit
material test applies on this same SDS1 law with its removal term
replaced by `C_(epsilon,kappa) M^(-sigma)`. There is no h source or
receiving cross. Its uniform full-mark spatial replacement is still
SDS11. Its fine face is SDS8 plus `m_*H(delta(r_f))`; its actual
de-noising loss stays at most `m_*|J|H(epsilon)`. The original common
noisy-logit statement does not become a uniform zero-noise cross-tag
claim through this law simplification.

## 6. Exact continuation obligation

After choosing M large enough to make SDS10 smaller than a fixed
fraction of the coarse gap, a sufficient unresolved condition is

    liminf_(alpha downarrow 0) liminf_(j to infinity)
      integral_J integral_(t_0)^(T-r_f)
                    [X_log^g+(7/8)D_q]dt dT >=0.          (SDS12)

An arbitrarily small fixed negative payment also suffices. One can
retain the exact expression `X_log^g+D_q-D_copy` instead. Integrating
SDS9, using SDS8 and SDS11, would then contradict the positive coarse
face and the already paid genuine receipts. The same statement with
the adaptive noisy quantities uses UAS's explicit small de-noising
cost and its paid common noisy-logit material test.

SDS12 has NOT been proved. In particular the curvature budget used
for the decoder cannot be inserted as a fresh positive reservoir in
SDS9. The new reconciliation removes unnecessary native stopping and
its receipts; it does not assign a favorable sign to the remaining
actual spatial coefficient covariance or pay an off-law free-flight
material trace.
