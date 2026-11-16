# The binary pair calibration can use spatial-only labels and rows

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **BIS26**, version 1.
Status: exact refinement of BIP26's snapshot realization; audit requested.
This is still a single-pair snapshot calibration. No actual native
fixed-horizon family or integrated-current obstruction is asserted.

Keep the full BIP26 v2 construction and pair algebra, frozen
65e3821788aa8505dc31281e833dbcc4671b071f. Its kernel K_h, output points
z and z'=z+D_0 w_0, and likelihood ratio

    R(y)=K_h(z'-y)/K_h(z-y)

are fixed. The sets {R<1} and {R>1} are nonempty open subsets of
phase space, as proved in BIP26. Therefore one can choose their points
y_minus=(x_minus,v_minus) and y_plus=(x_plus,v_plus) with
x_minus!=x_plus: each open set contains a spatial ball, so fixing
one endpoint never forces the other's spatial coordinate to agree.

Choose the segment Gamma between these two endpoints. Its spatial
projection is injective, because its affine spatial direction
x_plus-x_minus is nonzero. The continuity and intermediate-value
argument of BIP26 now proceeds on THIS segment. The four selected
points y_k have distinct likelihood ratios and thus are distinct
points of Gamma. Injectivity of its spatial projection gives

    x_1,x_2,x_3,x_4 all distinct.                      (BIS1)

For each epsilon, the atomic weights and all j,j' entries are exactly
BIP26's. The same fixed compact segment bounds every prior support.
No alteration of the pair-current algebra is needed.

Choose disjoint small spatial balls about x_1,...,x_4. Smooth spatial
bumps supported in these balls and equal to one near their centers
give a bounded smooth scalar function a_epsilon(x) in [lambda,Lambda]
with values (lambda,Lambda,lambda,Lambda) at the four centers. Hence

    q_epsilon(t,x,v,w)=a_epsilon(x)                   (BIS2)

realizes the coefficient vector and is independent of v,w,t, as well
as original-even. It remains one scalar factor with a fixed amplitude
budget. Its individual spatial derivatives may grow with epsilon.

Similarly choose a smooth F_epsilon:R^d->[0,1] which is zero near
x_1,x_2 and one near x_3,x_4. For example, sum the two disjoint
unit-height bumps at the latter centers. Define the immutable bit on
the four-atom prior to be I=F_epsilon(X). Thus the label is a function
of the spatial coordinate alone on its entire prior support, and
the smooth live test can be taken to be F_epsilon(x), independent of
velocity. Consequently

    Delta_w F_epsilon(x,v)=0 for EVERY physical velocity mark,
    Gamma_q F_epsilon=0,
    v.grad_x F_epsilon(x_k)=0 at each original atom.    (BIS3)

The last statement uses the flat neighborhoods of the four centers.
It is an instantaneous source identity only. The field generally
does not solve the common native backward equation on a future strip.

All BIP26 formulas therefore remain exact with spatial-only q and
spatial-only labels. In particular, for every fixed lambda<Lambda,

    J_q/B_color=-(Lambda-lambda)a/epsilon
                      +(lambda+Lambda)/2 ->-infinity. (BIS4)

The complete posterior pair information still has a fixed positive
limit after its scalar normalization, whereas the binary information
is quadratic in epsilon. The smooth spatial label and zero instantaneous
velocity jump energy do not remove that latent within-color information.

This refinement is consistent with the earlier MC covariance
calibration, which already used a spatial-only live field with zero
velocity jump energy, and with DJC's paid live crossvariation versus
unpaid coefficient current. Its exact additional scope is the fixed
K_h, arbitrary fixed positive contrast, four-atom Shannon ratio in
BIP26. It supplies no stronger actual-law chronology than BIP26 and
does not refute a dynamic native payment.

Dependencies: BIP26 v2 and its exact FHB/MC/DJC/LNC provenance. The
only additional argument is the open-set choice of endpoints with
distinct spatial projections and the elementary smooth bump realization.
