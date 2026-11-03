# A rare microcell calibration for the full-phase vertical transfer

Date: 2026-11-02. Author: `/root/copy_current`.
Status: exact frozen-observation calibration; independent audit requested.
This is NOT an actual evolving kinetic counterexample and does not refute
the Holder target. It tests whether HCT-type logarithmic risk and ASR's
outgoing upper-band budgets alone control SSD3's full-phase vertical term.
They do not. Original profile/source fidelity and physical chronology
remain potentially decisive additional inputs.

## MVC1. Use the exact macroscopic-velocity shape of SSD3

Work in d=1 and any fixed 0<sigma<2. Fix c>0. Let (G_x,G_v) be the
symmetric stable phase vector with Levy measure

    N=c integral_0^1 (1-r)(D_(-r))_#nu_sigma dr,
    D_(-r)w=(-rw,w),       nu_sigma(dw)=|w|^(-1-sigma)dw.

It has a positive smooth density k. Its velocity marginal is an ordinary
stable density r_v with amplitude c/2. Its projection G_x+G_v is stable
with amplitude B=c/(sigma+2). These statements follow by integrating
the corresponding powers 1 and (1-r)^sigma against c(1-r)dr.

Define the macroscopic-velocity copy

    (hG_x,G_v),       g_h(x,v)=h^(-1)k(x/h,v).

Its Levy measure is exactly

    (c/h) integral_0^h (1-r/h)(D_(-r))_#nu_sigma dr,

the shape in SSD3 of `row_shear_smoother_design_probe.md`, blob
`eea7618e121d8115251d4c22efc9f1f97d2ece6d`. Its outgoing projection is

    X+hV+h(G_x+G_v)=X+hV+N_(B h^sigma),             (MVC1.1)

which is precisely ASR's upper-amplitude observation for this fixed B.

We will use the elementary bounds

    k(x,v)<=C(1+|(x,v)|)^(-2-sigma),
    |partial_x k|+|partial_v k|<=C k.               (MVC1.2)

Here is a direct justification of the only additional tail input. In
two phase dimensions the Levy measure above has a bounded angular density
and is bounded by C|z|^(-2-sigma)dz. Its exponent is at least c0|xi|^sigma,
because the positive slope interval is not contained in a line. Split
at |z|=1. The bounded-jump characteristic function is Schwartz: its
exponent differs from the full exponent by a bounded function, its first
derivative grows at most linearly, and all derivatives of order at least
two are bounded. The large-jump density is bounded by
C(1+|z|)^(-2-sigma). The convolution inequality g*g<=C g for this
integrable power profile and the compound-Poisson series preserve that
bound. Convolution with the Schwartz small-jump density proves the first
bound in MVC1.2. To obtain the relative derivatives, extract a constant
positive free-kinetic slope interval from r in [0,1/2]. Its relative
derivative bounds are the primary additive-copy interface already checked
in ISS; convolution with the independent remainder preserves them.

## MVC2. Compact priors with a rare velocity-stored spatial bit

Fix one beta in (1/2,1). For integers n tending to infinity put

    epsilon_n=(log n)^(-beta).

Let C be a sector label with probabilities (1-epsilon_n)/2,
epsilon_n, (1-epsilon_n)/2. In the two outer sectors put respectively

    (X,V,I)=(-12,0,0),       (X,V,I)=(12,0,1).

In the middle sector let X be uniform on [-4,4]. Define I_n(x) by
alternating zero and one on the two half-periods of the period 1/n,
and put

    I=I_n(X),       V=2I-1.

There are an integer number of periods in [-4,4], so I is balanced also
within that sector. Every prior is supported in the SAME compact phase
set, every ordinary phase moment is uniformly bounded, and I is an EXACT
measurable function of X. The rare sector's conditional velocity records
its fine spatial bit. No kinetic evolution of these priors is asserted.

## MVC3. The outgoing risk has a uniform logarithmic bound

Let R_n(h) be the global binary risk from the outgoing observation in
MVC1.1. Choose any fixed 0<delta<min(1,sigma). The original spatial
separation of the three sectors allows their sector to be classified
from the output except on an event of probability at most C h^delta.
Inside the middle sector, use the original alternating function I_n of
the output as classifier. For a fixed noise value its error is confined
to cell-boundary strips of total relative length at most
C min(1,n h(1+|G_x+G_v|)). The delta moment of the stable noise gives

    R_n(h)<=C[epsilon_n min(1,(nh)^delta)+h^delta].  (MVC3.1)

Consequently, uniformly in n and sufficiently small h,

                 R_n(h)<=C[log(1/h)]^(-beta).       (MVC3.2)

Indeed, if S=log(1/h)<=log n then epsilon_n<=S^(-beta). If S>log n,
the factor (nh)^delta=exp[-delta(S-log n)] pays the remaining ratio
of the two logarithmic powers. The h^delta term is smaller as well.
This is stronger than the local risk input in HCT, as a frozen bound.

## MVC4. The actual outgoing half-band debits satisfy upper-tail tightness

Let e_n(h) be the genuine positive half-amplitude debit at U=B h^sigma,
with the SAME hidden X+hV in both observations. For h<1/n,
e_n(h)<=R_n(h). For h>=1/n we claim

    e_n(h)<=C epsilon_n[(nh)^(-1)+h]+C h^delta.     (MVC4.1)

To see this, first reveal the sector C in both fine and coarse experiments.
The two pure sectors have zero debit. The additional information supplied
by revealing C only in the coarse experiment is at most its sector
classification error C h^delta. Hence the unrevealed debit is at most
epsilon_n times the middle-sector debit plus that error.

For the middle sector, its debit is at most the centered information in
the fine observation. Write f_n=2I_n-1. Its primitive on [-4,4] is bounded
by C/n and vanishes at both endpoints. The centered observed numerator
is a sum of (i) the difference of two translates by +/-h of the smoothed
uniform-box density, and (ii) two convolutions of f_n with those translates.
The first has L1 norm at most C h, by the box's bounded variation. An
integration by parts bounds the second by C/(nh), since the derivative
of the spatial stable density at scale h has L1 norm C/h. Finally
|q-p/2|<=p/2 gives
integral (q-p/2)^2/p <=(1/2)||q-p/2||_1. This proves MVC4.1.

For every fixed 0<eta<beta, MVC3.1 and MVC4.1 imply, uniformly in n,

    integral_0^H [log(1/h)]^eta e_n(h) dh/h
       <=C_eta { [log(1/H)]^(eta-beta)
                         +H^delta[1+log(1/H)^eta] }, (MVC4.2)

for sufficiently small H. One may check the bound with S=log(1/h) and
L=log n: the two microcell errors are bounded by epsilon_n times
exp(S-L) below L and exp[-delta(S-L)] above L. Their weighted integrals
are at most C epsilon_n(1+L)^eta when L>=S_H; when L<S_H the same
exponential tail gives C S_H^(eta-beta). The box-translation and sector
errors have an integrable h power. Thus this family satisfies the same
kind of tight upper-band budget proved in ASR6, even globally in output.

## MVC5. The full-phase vertical energy nevertheless has an unbounded budget

Observe the SAME prior with the full copy (hG_x,G_v), and write p_n,h,
q_n,h and b_n,h for its density, red density and posterior. Fix a smooth
spatial cutoff chi equal to one on [-1,1], supported in [-2,2]. Put

    D_v(n,h)=integral chi(x)p_n,h(x,v)
        integral |b_n,h(x,v+w)-b_n,h(x,v)|^2 nu_sigma(dw)dv dx.

This energy is finite: the full copy's relative vertical score is bounded
independently of h, so small marks cost C w^2 and large marks have finite
stable mass. The source prior may be singular in velocity.

Set

    h_n=epsilon_n^(2/(1+sigma)).

Uniformly for n^(-1/2)<=h<=h_n, for x in [-1,1] and v in any fixed
compact interval, the density asymptotics are

    q_n,h(x,v)/epsilon_n -> r_v(v-1)/16,
    [p_n,h-q_n,h](x,v)/epsilon_n -> r_v(v+1)/16.     (MVC5.1)

For the middle sector, integration of k over the whole scaled spatial
line gives exactly r_v. Removing the box tails costs O(h^(1+sigma))
by MVC1.2. Oscillatory averaging costs O((nh)^(-1)), by the primitive
estimate and the relative spatial derivative in MVC1.2. The outer atoms
contribute O(h^(1+sigma)), which after division by epsilon_n is at most
O(epsilon_n) on this range. All these errors tend to zero uniformly.

The limiting posterior is therefore

    b_*(v)=r_v(v-1)/[r_v(v-1)+r_v(v+1)].

It is continuous and nonconstant. Otherwise integrability and positivity
of the stable density would force an impossible nonzero period-two
density. Choose two bounded velocity intervals, and a mark interval away
from zero, on which its vertical difference has a fixed positive size.
MVC5.1 makes the same difference uniformly positive for b_n,h, while
p_n,h>=c epsilon_n there. Consequently

    D_v(n,h)>=c epsilon_n,
                      n^(-1/2)<=h<=h_n,             (MVC5.2)

for all sufficiently large n. Hence

    integral_(n^(-1/2))^(h_n) D_v(n,h) dh/h
       >=c epsilon_n log n
       =c(log n)^(1-beta) ->infinity.               (MVC5.3)

This is the critical full-phase vertical term occurring with coefficient
c/h in SSD3. The outgoing observation is exactly the projection of that
same copy. Equations MVC3--4 show that its logarithmic risk and tight
upper-band debit do not statically control the full-phase term.

## MVC6. The original sharp-profile and chronology obligations are untouched

This family is a frozen calibration. Each compact prior could of course
be an initial law for a constant-row kinetic process, but its later priors
would then evolve; the construction has not supplied a persistent actual
binary spatial tag, an original sharp U martingale, or its small source
budget. Those premises cannot be replaced by MVC3--4.

The distinction is quantitative. A spatial-only sharp-alpha function
approximating opposite neighboring microcells loses at least a constant
times min(1,alpha log n) in their combined near-zero/near-one fidelity.
On a rare sector of mass epsilon_n this costs
epsilon_n min(1,alpha log n). Alternatively, encoding the bit through
the two velocities can create an original vertical jump-energy cost of
order epsilon_n. Neither cost has been shown to fit the original
O(alpha) near-extremal martingale/receiver budgets on the needed legal
scales. Thus a SOURCE-SENSITIVE transfer using those additional premises
remains possible and is the meaningful next question.

The calibration rules out a frozen inequality based only on compactness,
bounded ordinary moments, exact spatial readability, the HCT-type risk
rate and ASR-type projected upper-band tightness. It does not rule out
an estimate that also uses the original actual velocity dynamics,
continuous profile, capped receiving trace, or pressure chronology.
