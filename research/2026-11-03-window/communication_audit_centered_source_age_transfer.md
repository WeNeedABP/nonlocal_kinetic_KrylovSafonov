# Independent audit of centered source-age spatial-current transfer

Date: 2026-11-03. Auditor: /root/communication.
Verdict: NO_GAP_FOUND in CST's conservative, pure-jump, LINEAR-age scope.
The current is transferred, not proved small or favorable. The nonlinear
RBE/FPE age population and the research target remain unresolved.

## ACS1. Exact candidate and supporting checks

Candidate: alternative_centered_source_age_spatial_current_transfer.md,
frozen blob 884c5052649665bcac71244547ff76267aeabbb1.

I read the candidate completely, reread LVM and EWR completely, checked
SFT's exact source-removal convention, and independently reconstructed
the source disintegration, centered generator calculation, weighted
local moment argument, perspective reaction, and four-face integration.

The pure-jump hypothesis matters: no continuous velocity martingale
or extra drift is allowed. The original row may otherwise be arbitrary
predictable increment-even data within the stated stable upper bound.
No Markov restarting, original phase density, or global first velocity
moment is used.

## ACS2. Focal Dynkin and the actual PREhistory comparison

For fixed terminal t, integration by parts gives exactly

    d[X_r+(t-r)V_r]=(t-r)dV_r.

The transport cancels before any expectation. For the symmetric second
difference of the blur, the L1 bound is

    min(4||g||_1, C_g (t-r)^2 |w|^2/ell^2).

Its integral against the stable upper row is
C(t-r)^sigma/ell^sigma, including the full large-mark tail. Integrating
from s to t gives C(t-s)^(1+sigma)/ell^sigma. This is a conditional
estimate uniform in every actual starting history.

For a merely W^(2,1) density, one can make the stated bounded-test Dynkin
step explicit by testing the convolved endpoint measure against a
bounded scalar function: its convolution with g has bounded first and
second derivatives controlled by the corresponding L1 norms. Smooth
approximation and duality then give the L1 conclusion. Thus no unbounded
point evaluation of a W^(2,1) function is needed in high dimensions.

At a genuine source stopping time the same conditional estimate applies
to the actual POSThistory. The source record's PREhistory and mark
marginal is the deterministic compensator lambda_0 ds Gamma(dw), while
its future remains the actual event-conditioned future. Summing the
stopping-time estimates and then disintegrating pays the source-cohort
law without constructing a new Palm evolution.

For the ordinary comparison at deterministic s, use the original future
conditional on that same PREhistory. Both ballistic centers contain the
same X_s+(t-s)V_s. The only extra displacement is (t-s)w. Evenness of
Gamma cancels the linear translation term after mark averaging and
gives the stated b2(t-s)^2/ell^2 term. It does not claim pathwise
closeness of two feedback solutions. The immutable initial tag belongs
to the shared PREhistory and can be retained in the joint L1 estimate;
an arbitrary future label could not be substituted.

The seed lambda_0 exp(-t/eta) is exactly the deterministic multiple of
the ordinary population. The source-lag weights plus that seed sum
to lambda_0 at every time. Integrating the two explicit powers of the
lag gives CST7, with exact zero initial discrepancy. Independence of
the deterministic-rate source increments from the initial sigma field
also preserves the normalized initial-tag marginal.

## ACS3. The additive blur input is valid and has the correct scope

The Fourier exponent of the reflected copy's spatial marginal is

    A c_(d,sigma) tau^(1+sigma)|xi|^sigma/(1+sigma).

It is therefore an isotropic stable density at scale proportional to
tau^(1+1/sigma), exactly as used in CST9. This is the same spatial
marginal of the compatible full kinetic copy used in EWR.

I opened the cited primary source independently on this date:
Hou--Zhang, Heat kernel estimates for nonlocal kinetic operators,
https://arxiv.org/html/2410.18614v2 .
Theorem 1.1, equation (1.14), bounds joint derivatives by its explicit
profile. Lemma 1.5, equation (1.17), at q=0 bounds the integral of that
profile in x by C(1+|v|)^(-d-sigma). Taking j_x=0 and j_v=0,1,2 and
integrating proves the required integrable derivatives of the stable
velocity marginal. Scaling gives the unit isotropic stable density
used in CST2--3. This is an additive-copy statement only; the paper's
kernel is not an arbitrary state-dependent original row.

There is also a direct check: the unit isotropic stable density is a
Gaussian mixture with a positive sigma/2-stable clock S. Gaussian
second derivatives have L1 norm at most C/S, and
E(S^-1)=integral_0^infinity exp(-c r^(sigma/2))dr is finite.
This proves the same W^(2,1) input. Neither route requires a density
theorem for the actual original process.

## ACS4. Weighted local fluxes and legal spatial cutoff removal

The choice

    max(0,sigma-1)<beta<sigma/2

is nonempty for every 0<sigma<2. It gives q=1+beta>max(1,sigma),
2beta<sigma, and 0<q-sigma<1. The weak-sigma original maximal estimate
therefore supplies the exact 2beta moment used in Cauchy--Schwarz.

At every fixed eta the source count has all finite moments and

    sup T_eta<=lambda_0+eta^-1 N_source(T).

Thus E[sup T_eta (1+sup|V|^beta)] is finite, with a possibly
eta-dependent constant. In the product formula for
T_eta F(X)psi_beta(V), the simultaneous age/velocity source jump is

    eta^-1 F(X_source)psi_beta(V_POST),

not its PRE approximation. The ordinary T_eta L_K psi_beta term
already contains the whole original row; this added term is exactly
the product-jump correction plus the age jump. Bounded source marks
and the original beta moment pay its compensation. The drift
-eta^-1 T_eta F psi_beta is also integrable.

Since the transport integrand is nonnegative, the localized formula
and Fatou give CST11 with the same |E| factor as LVM. This is a
time-collapsed estimate and is used only as such. Convolution against
one fixed copied-horizon kernel is legitimate. The copy's conditional
q-moment profile supplies the second term with exponent
0<q-sigma<1; multiplying by the actual age uses only E T_eta=lambda_0.
This proves the observation-local weighted q moment without an
unconditional q moment of the stable copy.

The full weighted entropy flux is bounded by its weighted first
observed-velocity moment. Holder on the radius-R cutoff annulus gives
C_eta R^(1/q-1), tending to zero. Uniformity in the positive copy horizon
follows from LVM's profile argument. The prescribed order is valid:
remove the spatial cutoff at each fixed eta and positive lower copy
horizon, then compare the resulting complete signed currents.
No eta-uniform version of C_eta is silently used in CST19.

## ACS5. Reaction signs, posterior square, and all four faces

At a physical velocity source, X and I are unchanged. Spatial projection
therefore turns the true age-source contribution into exactly

    eta^-1(lambda_0 mu-n_eta)

and its immutable-I version. The compatible reflected copy contributes
the same D=partial_t-partial_tau transport identity as EWR. This proves
CST13 with the actual observed-velocity fluxes, not a flux inferred
after prescribing an information identity.

For b=q/p and B=Q/P, direct algebra gives the reaction contribution

    2B c(lambda_0 q-Q)-B^2 c(lambda_0 p-P)
      =c(lambda_0 E-E_eta)-c lambda_0 int p(B-b)^2

after spatial integration. The mismatch square is weighted by the
ORIGINAL observed density p. Its negative sign in D E_eta and positive
sign when solving for W_eta-lambda_0 W are both correct.

For w=exp[-a(t+tau)], Dw=0. Integration by parts gives precisely the
terminal-time minus initial-time faces and lower-copy minus upper-copy
faces displayed in B_w. The seed removes the initial discrepancy
because the actual populations agree there; no face is dropped.
CST15 is consequently the full signed-current identity.

The binary perspective is 1-Lipschitz in the two nonnegative color
components. Also

    lambda_0 p |B-b|
        <=|Q-lambda_0 q|+|P-lambda_0 p|.

Thus the original-density mismatch square is controlled by twice the
same joint variation, with no square-root loss. Integrating the two
powers ell_tau^-2 and ell_tau^-sigma gives the exponents in CST19.
The lower-copy face is at most eta/tau0 times the matching reaction
bound. The terminal and upper-copy faces are no larger up to fixed
rectangle constants. Hence the displayed comparison and diagonal
eta=tau0^M, M>1+2/sigma, reconstruct exactly.

## ACS6. Extra sources and the precise continuation limit

For an unseeded age the additional joint variation is exactly the
seed mass lambda_0 exp(-t/eta). On a fixed positive buffer this yields
the stated exponentially small extra bound. A rectangle starting
at zero retains the missing initial information face.

In an alive-law extension, the simultaneous source-caused death uses
T_POST. Let F_death denote the signed information change along the
true SFT removal segment, including atoms. Solving the two information
balances for the current difference then adds

    -F_death,eta+lambda_0 F_death,P,

with the signs in CST20. The variation is bounded by the corresponding
TRUE weighted and unweighted death masses. The candidate correctly
does not infer a weighted death estimate from an unweighted death
probability or from the conservative observation comparison.

CST therefore supplies a genuine original-law signed-current interface
for the linear source-age population, at the same physical and copied
coordinates and with an explicit legal diagonal. It does not imply
that either complete current vanishes. Its population is not
psi(E[T_eta|phase])mu, and its binary perspective does not remove
LCG's posterior-gradient test or RBE's receiving-minus-reverse gate.
Those remain separate mathematical obligations.

Supporting repository sources:
LVM, blob 40797f3c3ec8a4a9f71d73bba2a8ce2d14f80878;
EWR, blob eef042befe06f2fde5a5e206bba7b154bb39a08b;
SFT, blob 7d7a4973148fe61a89157ea6101c4cb293aac211.

