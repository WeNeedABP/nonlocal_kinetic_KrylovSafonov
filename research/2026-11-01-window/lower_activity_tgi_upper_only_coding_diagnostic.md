# A dynamic upper-only coding diagnostic for the TGI interface

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: proved auxiliary diagnostic and an exact lower-floor observation.
This is NOT a counterexample to the repository target, NOT a replacement
for TGI's same fixed law, and NOT a claimed obstruction under stable lower
ellipticity. The construction deliberately has no lower jump bound.
Its purpose is to separate the available compensator/mean-flux facts from
the additional lower-activity estimate still needed by TGI.

## UCD1. An even continuous compensator can encode a past-known scalar

Fix 0<sigma<2, h,r>0, a=h/r^sigma, and an upper constant Lambda>0.
Let B be standard normal, revealed at time zero, and put b=tanh(B).
For integers n sufficiently large define

    kappa=n^(-2), eta=Delta=n^(-8),
    epsilon^sigma=c_Lambda a Delta eta/n=c_Lambda a n^(-17).

The positive constant c_Lambda is fixed sufficiently small below. Let
M be a compound-Poisson martingale whose jumps occur only in the pulse
[3h/4,3h/4+h Delta], at rate n/(h Delta). A jump is

    W=epsilon r S (1+kappa b+eta U),

where S is a fresh symmetric sign and U is fresh uniform on [-1,1].
Conditional on B all jump variables and times are independent. The even
predictable jump density equals

    K_B(t,w)= [n/(4h Delta epsilon r eta)]
       1_{t in pulse}
       (1_{|w-epsilon r(1+kappa b)|<epsilon r eta}
        +1_{|w+epsilon r(1+kappa b)|<epsilon r eta}).

For n large, its support lies in epsilon r/2<|w|<2epsilon r. Therefore
K_B(t,w)<=Lambda |w|^(-1-sigma), uniformly in n and B, provided
c_Lambda<=2^(1-sigma)Lambda, for example. This follows directly from

    [n/(4h Delta epsilon r eta)] (2epsilon r)^(1+sigma)
       =2^(sigma-1) n epsilon^sigma/(a Delta eta).

The density is even, its compensator is absolutely continuous in time
and mark, and M is a genuine square-integrable martingale. In particular
E[M_t|B]=0. It is a history-adaptive upper-bounded row; no assertion of a
state-only common coefficient is made.

Set l=h/4 and R=integral_0^h M_t dt. Let N be its pulse count and
K=sum_(i<=N) S_i. If T_i are the pulse times, then

    Y:=R/(epsilon r l)
       = K(1+kappa b)+E_n,
    |E_n| <= 10 N n^(-8).

Indeed (h-T_i)/l lies in [1-4Delta,1]. The error accounts for this time
variation and for eta U_i; the displayed constant is valid for large n.

The event

    G_n={N<=2n, 0<|K|<=n}

has probability tending to one. Here N is Poisson(n), E K^2=n, and
P(K=0)<=C n^(-1/2). The last estimate follows from the Fourier identity

    P(K=0)=(2pi)^(-1) integral_(-pi)^pi exp(n(cos t-1))dt

and 1-cos t>=c t^2 on [-pi,pi]. On G_n,

    |Y-K| <= n^(-1)+20n^(-7)<1/2.

Thus K is recovered by rounding the exact real-valued Y to the nearest
integer. On the event that this integer is nonzero, the estimator

    bhat=(Y/K-1)/kappa

satisfies |bhat-b|<=20n^(-5). Define it arbitrarily otherwise. After
clipping to (-1,1), applying arctanh, and defining the result arbitrarily
at clipped endpoints, one obtains Bhat->B in probability. One can use
clipping at 1-n^(-1) to make this prescription everywhere finite.

For every fixed finite equal-Gaussian-mass quantizer of B its decoded
error tends to zero. The finite-alphabet entropy inequality consequently
gives

    I(B;R) -> infinity.

This argument uses only finite quantizers; it does not require existence
of differential entropy or a density for R.

## UCD2. The signal is negligible and has zero conditional mean

The same process satisfies

    E[R|B]=0,
    E R^2 <= C h^2 r^2 n epsilon^2.

The second identity follows either by the compensated-Poisson isometry
for R=integral (h-t)dM_t or by conditioning on the independent jumps.
Since n epsilon^2=C a^(2/sigma)n^(1-34/sigma),
R/(hr)->0 in L2 for fixed a, while the exact endpoint reveals B with
arbitrarily small error. Also its bounded stable upper density gives the
usual upper maximal-tail and time-integrated remainder-tail estimates.

If C is an independent standard Cauchy variable, comparison with its
unshifted density gives

    I(B;R+delta hr C)
       <=C E log(1+|R/(delta hr)|^2)
       <=C delta^(-2) n epsilon^2.

Hence a deterministic delta_n down to zero can be chosen with the noisy
information tending to zero while the raw information diverges. For
example delta_n=(n epsilon^2)^(1/4) has this property once n epsilon^2<1.
All these conclusions occur with an actual symmetric jump compensator
and exact zero conditional mean. They do not arise merely from an
arbitrary terminal random-variable construction.

The construction varies with n and lets its row depend on past-known B.
Neither a single fixed coefficient field nor a carrier occupation is
constructed. The example therefore rules out only attempts to deduce
TGI's raw/noisy stability from stable UPPER control, symmetry, continuous
compensators, vanishing residual amplitude, and conditional mean zero
alone. It does not rule out using the actual lower floor, common field,
or fixed-source chronology.

## UCD3. The actual TGI remainder retains a lower stable floor

There is an exact positive fact on the actual TGI side. Choose its finite
Gaussian channel constant small enough that

    J_r(w)<= (lambda/2)|w|^(-d-sigma)  on 0<|w|<R_*.

This is possible uniformly in r because
sup_z gamma_I(z)|z|^(d+sigma)<infinity. The remaining physical row then
satisfies, pathwise,

    (lambda/2)|w|^(-d-sigma) <= K_t(w)-J_r(w)
                              <=Lambda|w|^(-d-sigma)

on that ball. TGI2's orthogonality argument preserves its compensator
identities after the COMPLETE selected clock, source history, and any
bounded selected-clock likelihood have been conditioned upon. Hence
this lower bound survives in exactly the conditional remainder law used
by TGI. No additive/frozen-coefficient assertion is involved.

By contrast, UCD1 has zero density off two tiny mark intervals and
therefore violates this retained lower floor very strongly. Adding an
independent lower stable component to UCD1 does not preserve the claimed
decoder: its spatial fluctuation is of order h^(1+1/sigma), whereas the
coding lattice has the far smaller scale epsilon r h. This observation
is a scale comparison, not a general proof that adaptive coding is
impossible under a lower floor.

A sufficient genuinely new estimate would bound the raw residual
channel in TGI under this retained lower floor and its common original
field. Alternatively, it could show overlap of residual spatial endpoint
laws for the two reflected hidden innovations, with the SAME source,
selected times, and spatial sum A retained. The source-gauge bounds and
FCO's cap-free collision estimate do not currently supply this spatial
endpoint-overlap estimate.

## Sources and exact scope

The conditional experiment, source labels, and finite Gaussian channel
are those of carrier_packing_two_gaussian_hidden_innovation.md, audited
in root_two_gaussian_innovation_audit.md. The present construction is an
independent diagnostic and is not substituted into that experiment.
The target problem and its ellipticity hypotheses are unchanged.
