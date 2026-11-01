# Bounded positive remainders have a cap-independent Fisher perturbation

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: direct same-pair Gaussian calculation and retained-clock moment
bound. Independent audit requested. This pays a Gaussian-current
remainder; it does not by itself pay the terminal-Doob response in RCI7.

Inputs: root GRF `root_gaussian_relative_fisher.md`; RCI; GHC. The
regularized perspective entropy is psi(r)=(1+r)log(1+r)-r.

## RFS1. Gaussian Fisher stability under a dominated added population

Let mu,nu,beta be finite positive latent measures, with masses M,N,B,
M>0, and 0<=beta<=K mu. Apply the SAME nondegenerate Gaussian covariance
Sigma to all three, obtaining m,n,b. Any other common observation can
be applied first and absorbed in these latent measures. Put

    rho0=m+n, rho1=m+n+b,
    J(rho||m)=integral rho grad log(rho/m) tensor grad log(rho/m).

Thus J(rho0||m) is exactly the psi relative-Fisher matrix of (m,n).
Without a cap or entropy hypothesis it may be infinite. In that general
case define DeltaJ by integrating the POINTWISE difference of the two
Fisher densities; the proof below shows that difference is absolutely
integrable. It is a literal difference of the integrated Fisher matrices
whenever those matrices are finite, in particular in the actual capped
application. There is a dimension-free constant C such that, as forms,

    -C K(M+N) Sigma^(-1)
       <=DeltaJ
       <=C K(M+N) Sigma^(-1).                        (RFS1)

No bound on nu/mu, no entropy bound for nu, and no regularity or
Gaussianity of the latent priors is needed. Zero beta is immediate.

Proof. For a direction e let s0=e.grad log(rho0/m) and
sb=e.grad log(b/m). The exact numerator-mixture identity, first pointwise in density, is

    DeltaJ_e=J_e(b||m)-C_e,
    C_e=integral rho0 b/(rho0+b) (s0-sb)^2>=0.        (RFS2)

It follows by expanding the square of
(rho0 s0+b sb)/(rho0+b). Since b<=K m,

    C_e<=2 K integral m s0^2+2 J_e(b||m).            (RFS3)

The first term is REVERSE relative Fisher J_e(m||rho0), not the
possibly large J_e(rho0||m). The latent numerator mu is dominated by
mu+nu with cap one. GRF therefore gives, with A=e^T Sigma^(-1)e,

    J_e(m||rho0)
       <=8 M A[1+log((M+N)/M)]<=8(M+N)A.            (RFS4)

Likewise GRF for beta<=K mu gives

    J_e(b||m)<=8 B A[1+log(KM/B)]<=8 K M A.          (RFS5)

The scalar inequality x[1+log(1/x)]<=1 for 0<x<=1 pays the last
step. Combining RFS2--5 proves RFS1. Gaussian smoothing
justifies the pointwise scores. RFS3--5 prove absolute integrability
of their pointwise Fisher-density difference, even if the two separate
Fisher matrices are infinite; no infinity-minus-infinity subtraction
is used. In particular the bound is uniform when the
relative entropy of n with respect to m diverges.

Polarization in the Sigma metric gives the bilinear consequence

    |e^T DeltaJ f|
      <=C K(M+N) sqrt(e^T Sigma^(-1)e)
                         sqrt(f^T Sigma^(-1)f).       (RFS6)

This is stronger than bounding the two Fisher matrices separately:
the latter would retain the entropy or ratio cap of the large recent
population. Positivity and domination of the added remainder are used
essentially in RFS2--3.

## RFS2. Consequence for the exact Gaussian flux correction

Use current coordinates (x,v) and let B_kin be the free-transport
matrix B_kin(x,v)=(v,0). Suppose Sigma is the future Gaussian Gram plus
an arbitrary nonnegative spatial-only base covariance. Its continuous
current-time covariance derivative is

    C= B_kin Sigma+Sigma B_kin^T;

spatial-only base covariance has zero contribution to this formula.
For pairs with finite Fisher matrix define
Q_G=P_R-P_phys=-(1/2) C:J; this includes the actual capped pairs.
For the unrestricted abstract statement interpret its difference by
the integrable pointwise difference from RFS1. Then RFS1 gives

    |Q_G(m,n+b)-Q_G(m,n)|
       <=C_d K(M+N)
                  sqrt(tr[Sigma_vv (Sigma^(-1))_xx]). (RFS7)

Indeed whiten DeltaJ by Sigma^(1/2); its operator norm is at most
C K(M+N). The trace norm of the symmetrized matrix
Sigma^(-1/2) B_kin Sigma^(1/2) is at most a dimension constant times
its Hilbert--Schmidt norm. The squared latter norm is
tr[Sigma_vv (Sigma^(-1))_xx]. A positive spatial base covariance can
only decrease this inverse-block expression, so RFS7 is uniform as
that base covariance decreases to zero whenever the future Gram is
positive definite.

This statement is pointwise in every retained clock and history label.
The added beta may depend arbitrarily and measurably on that clock,
provided beta<=K mu. It therefore applies to the actual positive
future-birth remainder of a terminal-Doob pair, relative to the
same old weight and the attenuated current recent population.

## RFS3. An explicit isotropic stable-clock estimate

For an especially transparent retained subclock use isotropic Gaussian
atoms q I_d, so the future Gram over a lag ell has blocks

    Sigma_future=tau [[S2 I,-S1 I],[-S1 I,S0 I]],
    Sj=sum q a^j, 0<a<ell,
    intensity c da dq/q^(1+alpha), alpha=sigma/2.

Only q<=Q are kept. A deterministic isotropic stable subchannel is
available under a global stable lower floor; a label with this same
q intensity may also be used for an auxiliary observation when the
actual selected physical marks are truncated. The actual mark law
then remains in the physical state operator, as in RCI1.

The expression in RFS7 is exactly

    sqrt(d) S0/sqrt(S0 S2-S1^2).                     (RFS8)

Let Q_L,Q_R be q sums in the first and last quarters of the time
interval. Their distance is at least ell/2. More generally, each
atom is at distance at least ell/4 from one of those two bands.
The pair-sum identity for the determinant gives

    S0 S2-S1^2=sum_(i<j)q_i q_j(a_i-a_j)^2
                         >=c ell^2 S0 min(Q_L,Q_R). (RFS9)

Consequently RFS8 is at most
C_d ell^(-1) sqrt(S0/min(Q_L,Q_R)). All quantities are positive
almost surely because every nonempty time band has infinite lower
small-q activity.

Rescale a=ell u and q=ell^(1/alpha) z. If the upper cutoff is
Q=Q0 ell^(1/alpha), the rescaled clock has a FIXED upper z cutoff
Q0>0. Its band sums have all positive and negative moments. Positive
moments follow from bounded-jump Poisson exponential moments; negative
moments follow from the Laplace formula and the retained small-z
stable exponent (the Laplace exponent is >=c lambda^alpha for large
lambda). Cauchy--Schwarz in RFS9 therefore proves

    E sqrt(tr[Sigma_vv (Sigma^(-1))_xx])<=C/ell.       (RFS10)

The constant is independent of the spatial base covariance and ell.
The temperature tau cancels from this expression.

For a FIXED physical upper cutoff Q, the same C/ell estimate holds
when sigma>1. More precisely, for 0<ell<=ell0(Q),

    E sqrt(tr[Sigma_vv (Sigma^(-1))_xx])
      <= C times
        ell^(-1),                      sigma>1,
        ell^(-1)[1+log(1/ell)],         sigma=1,
        ell^(-1/sigma),                 0<sigma<1.   (RFS11)

Here is a proof that keeps the threshold explicit. The rescaled upper
cutoff is L=Q ell^(-1/alpha)>=1. Each rescaled band sum has negative
half moment uniformly bounded in L, by retaining only z<=1. Also

    sqrt(S/min(Q_L,Q_R))
       <=sqrt(S/Q_L)+sqrt(S/Q_R).

For the first term split S=Q_L+Q_rest; independence gives
E sqrt(S/Q_L)<=1+E sqrt(Q_rest) E Q_L^(-1/2).
The contribution z<=1 has bounded square-root moment. For z>1 use
sqrt(sum z_i)<=sum sqrt(z_i), and the Poisson formula bounds its
expectation by C integral_1^L z^(-alpha-1/2)dz. This is bounded for
alpha>1/2, logarithmic for alpha=1/2, and O(L^(1/2-alpha)) below it.
Substitution gives exactly RFS11. The other band is identical.

## RFS4. Actual future-birth scope and the unclosed response

For a terminal-Doob recent weight, write

    n_Doob=n_base+b_clock,
    n_base=exp(-ell/h) times the current recent measure,
    0<=b_clock<=K_ell m,
    K_ell<=C(1-exp(-ell/h)).

The old prior m and n_base are independent of the future clock, but
the positive remainder is allowed to depend on it. Thus RFS7--10 give

    E |Q_G(m,n_Doob)-Q_G(m,n_base)|
       <=C (M+N_base) K_ell/ell
       <=C (M+N_base)/h                              (RFS12)

for the scale-truncated observation clock. For a fixed upper-q clock,
RFS12 also follows when sigma>1; at sigma<=1 use the explicit losses
in RFS11. After averaging actual past labels, the usual bounded old
mass and normalized recent mass pay M+N_base. No source-row derivative
or independent Palm translation has been introduced.

The scale-truncated version is a statement at a FIXED chosen lag ell:
its chosen q cutoff remains fixed while applying the Campbell identity.
If a later argument differentiates a family whose cutoff itself varies
with ell, its cutoff-boundary term must be included. RFS12 does not
silently differentiate such a changing clock family.

RFS12 is a paid same-law Gaussian-current remainder. It does not bound
P_phys(m,n_Doob)-P_phys(m,n_base), which still contains an unblurred
spatial score. Nor does it by itself bound the atom-time prior-response
sum in RCI7: its endpoint Palm priors and terminal weights must still
be retained. It can replace a crude entropy-dependent estimate of the
Gaussian part of that comparison. No strict coefficient or resolution
of the original Holder problem is claimed.

## RFS5. Rank-one angular clocks have the same bound

The scale-truncated result is not restricted to isotropic q I_d atoms.
Suppose the angular measure has the quantitative full-dimensional
nondegeneracy used in DGI, and the atoms have covariance
q L_(a,theta)L_(a,theta)^T with L=(-a theta,theta). Set
D_ell=diag(ell I_d,I_d). After a=ell u and
q=ell^(1/alpha)z, write

    Sigma_future=tau ell^(1/alpha) D_ell Gamma D_ell.

Since D_ell^(-1) B_kin D_ell=ell^(-1) B_kin, the trace factor in
RFS7 is bounded by

    C_d ell^(-1) sqrt(||Gamma|| ||Gamma^(-1)||).       (RFS13)

For the fixed rescaled cutoff z<=Q0, all positive moments of ||Gamma||
are finite by bounded-jump Poisson exponential moments. Its inverse
moments are those of the lower-active full-phase Gram: take two
separated time bands and a finite collection of small angular caps
spanning R^d in each, and retain their lower small-z intensities.
The usual Laplace small-ball bound for their positive stable sums
gives all inverse moments, uniformly in the original lag. These are
exactly DGI's quantitative angular inverse-Gram hypotheses; without
that angular nondegeneracy no such conclusion is asserted. Cauchy--
Schwarz in RFS13 proves RFS10 in this rank-one setting. Hence the
observation clock can be the directional clock required for fiberwise
ODG, on the same actual retained-subclock convention.

For a fixed unscaled q cutoff, split the rescaled clock independently
into z<=1 and 1<z<=L. Write Gamma=Gamma_small+Gamma_large. The small
part has all positive and negative moments, while
Gamma^(-1)<=Gamma_small^(-1). The large part satisfies
||Gamma_large||<=C sum z_i, and independence gives

    E sqrt(||Gamma_large|| ||Gamma_small^(-1)||)
       <=C E sqrt(sum z_i)
       <=C integral_1^L z^(-alpha-1/2)dz.

The small-part contribution is uniformly bounded. This reproduces
all three thresholds in RFS11 without requiring a positive moment
of order one of an untruncated stable clock.

## RFS6. Absolute heat-loss perturbation and an approximate Doob cancellation

For the same latent positive addition beta<=K mu, let G_q^e add
covariance q e e^T, and write

    L_q^e(m,n)=H(m,n)-H(G_q^e m,G_q^e n).

The Fisher stability estimate along Sigma+u e e^T gives

    |L_q^e(m,n+b)-L_q^e(m,n)|
       <=C K(M+N) log(1+q A), A=e^T Sigma^(-1)e.    (RFS14)

Indeed de Bruijn differentiates the difference of the losses as
one half of the Fisher-density difference. Sherman--Morrison gives
e^T(Sigma+u ee^T)^(-1)e=A/(1+u A), whose integral is log(1+qA).
The actual capped use has finite entropies. In the abstract case the
identity can instead be stated for finite heat increments of the
integrable Fisher difference, avoiding subtraction of infinite terms.

For 0<alpha<1,

    integral_0^infinity log(1+q A) dq/q^(1+alpha)
          =C_alpha A^alpha<infinity.                (RFS15)

This follows by scaling and integration by parts; both boundary terms
vanish. The same upper bound holds for a finite upper cutoff. The
common beta may vary with the OUTER q index when estimating a collection
of such heat losses: for each fixed q it is held fixed during the
inner interpolation u in [0,q]. No derivative of beta is being taken.

For current and terminal directions e=L_0, L_ell, the angular Gram
inverse moment gives E A^alpha<=C/ell for the scale-truncated clock.
Consequently each corresponding stable heat-loss perturbation is
bounded absolutely by C K(M+N)/ell. Unlike a bare entropy perturbation,
this difference has the small-q factor needed for integrability.

Let U_D(omega) be the actual terminal-Doob pair at current s, and let
U_base have the SAME old Doob weight but only the attenuated current
recent weight exp(-ell/h)Z_h(s). The latter prior is independent of
the future clock; the former adds the positive clock-dependent
future-birth remainder bounded by K_ell. Define L_a^D as the common
heat loss at U_D(omega), with its prior held fixed during an extra
heat addition in direction L_a. Combining RFS12, RFS14--15, and the
EXACT independent-prior GHC identity yields

    | E(P_R^D-P_phys^D) -(L_ell^D-L_0^D) |
                  <=C (M+N_base) K_ell/ell.          (RFS16)

Thus this is an O(1/h) error for K_ell<=C min(ell/h,1), uniformly in
the spatial base blur. The same conclusion uses a fixed upper-q
clock when sigma>1; for smaller sigma retain RFS11's displayed
Gaussian-current loss unless a scale-truncated clock is chosen.

RFS16 also pays the Mecke-integrated OBSERVATION-ONLY part of the
atom-time response in RCI5. Indeed each actual full-clock Gaussian
correction is its sum over atom directions, and Mecke evaluates that
sum using the same actual Palm prior. No continuity or bounded
variation of its dependence on the atom time is required. Accordingly,
the old generic interior-variation debt in RCI7 is narrowed: after
RFS16 the remaining response is its endpoint/Palm-prior contribution,
not an additional unestimated Gaussian-direction rotation.

This does not compare the actual incoming Palm prior with the
no-extra-atom prior before the heat addition. The precise remaining
term is recorded in RCI5 below.
