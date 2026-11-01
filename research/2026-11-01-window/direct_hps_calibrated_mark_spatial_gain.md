# A weighted accepted-event bound for calibrated phase writes

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: proved proper-class all-orders spatial Fourier gain; independent
audit requested. This is not the arbitrary measurable-row Holder theorem.

Sources: PPM and `direct_packet_spatial_reset_gain.md` (SRG), for the
positive killed-frequency representation and the no-spatial-reset bound.
The proof below is independent of the superlacunary bootstrap in
`direct_hps_allorders_spatial_gain.md` (HSG). It gives a weaker positive
Fourier power under different hypotheses, including a range beyond HSG.

## CMS1. Hypotheses and conclusion

Work in dimension `d>=1`, with `0<sigma<2`, `p=1+sigma`, and

    nu(dw)=|w|^(-d-sigma)dw,
    integral (1-cos(eta.w))nu(dw)=c_(d,sigma)|eta|^sigma.

At physical time `s` and mark `w`, let `mu_(s,w)(dn,dm)` be the
nonnegative Fourier variation measure used in the actual positive
majorant. Assume its mass is at most `epsilon<a0`, and put `q=epsilon/a0`.
In addition, assume for `mu_(s,w)`-almost every write, uniformly in `s,w`,

    |m| |w| <= C_cal,
    |n| <= C_g (1+|m|)^a,                 0<a<p.       (CMS1)

No discreteness, lacunarity, separation, or mark lower bound is required.
The coefficient may have arbitrary Borel dependence on time and mark.
The usual Hermitian/increment-even conventions are understood when the
measures come from an actual real stable-comparable coefficient.

There exists `gamma>0`, depending only on the structural constants and
the contrast `q<1`, with

    0<gamma<min(1,a,2-sigma),
    zeta=gamma(1/a-1/p)>0,                            (CMS2)

such that every dominated actual spatial characteristic satisfies, for
`R=|xi|>=1` and `0<H<=t`,

    |E exp(i xi.X_t)|
      <= C R^(-zeta)
          +3 exp[-c(1-q)a0^(1/p) H R^(sigma/p)].      (CMS3)

The constant `C` is independent of the initial phase probability and
terminal time. Thus this is a full-series positive spatial Fourier power
on every buffered time interval. A small positive `zeta` alone does not
imply a spatial density or solve the source-domination gate.

For the resonant HPS shells, `|m_j||w|<=2`. Hence (CMS3) applies to
arbitrary calibrated packets with `|k_j|<=C(1+|m_j|)^a`, `a<1+sigma`,
without superlacunarity. In particular it covers `sigma<a<1+sigma`,
which HSG's deterministic bootstrap does not cover. Where HSG applies,
its arbitrary polynomial decay is substantially stronger than CMS3.

## CMS2. The exact chain and its weighted mark row

Use the killed backward frequency process from SRG. Its baseline rate,
accepted rate, and death rate are

    lambda(eta)=a0 c_(d,sigma)|eta|^sigma,
    J_(s,eta)(dn,dm)
       =integral (1-cos(eta.w))mu_(s,w)(dn,dm)nu(dw),
    death=lambda-J(all)>=(1-q)lambda.

Between events `Xi` is constant and `Eta'=Xi`. An accepted event adds
`(n,m)`. The probability of at least `k` accepted events is at most
`q^k`, so the killed chain has no finite-time explosion. Taking absolute
values in the exact Fourier words bounds every initial-probability
characteristic by its survival probability.

Fix `Z>=1` and the weight

    W_Z(eta)=(1+|eta|/Z)^gamma.

For `eta!=0`, write `B_(s,eta)=J_(s,eta)/lambda(eta)`. The triangle
inequality and calibration give

    W_Z(eta+m)/W_Z(eta)
      <=(1+|m|/(Z+|eta|))^gamma
      <=(1+C_cal/((Z+|eta|)|w|))^gamma.

Changing variables `u=|eta|w`, with `e=eta/|eta|`, yields

    integral W_Z(eta+m) B_(s,eta)(dn,dm)
      <=q[1+D_gamma] W_Z(eta),                         (CMS4)

    D_gamma = c_(d,sigma)^(-1) integral
       (1-cos(e.u))[(1+C_cal/|u|)^gamma-1]
                                     |u|^(-d-sigma)du.

Rotation invariance makes this independent of the unit vector `e`.
For any fixed `gamma_0<min(1,2-sigma)`,

    0<=D_gamma<=C_mark gamma,          0<gamma<=gamma_0. (CMS5)

Indeed, `(1+x)^gamma-1<=gamma log(1+x)(1+x)^gamma_0`.
Near zero the radial dominating integrand is
`O(r^(1-sigma-gamma_0) log(1/r))`, which is integrable; at infinity
it is bounded by an integrable multiple of `r^(-2-sigma)`.
At `eta=0`, the actual accepted rate is zero, so no normalized row is
needed there. No continuity of `mu` in time or frequency is used.

The same change of variables gives the mark-moment estimate

    integral |m|^gamma B_(s,eta)(dn,dm)
        <= C q |eta|^gamma,                            (CMS6)

because `integral (1-cos(e.u))|u|^(-d-sigma-gamma)du` is finite when
`gamma<2-sigma`. This is a normalized incoming-frequency moment;
the corresponding uniform per-mark spatial moment need not be finite.

## CMS3. Uniform control of one free flight

Start at spatial frequency `xi_0`, `R=|xi_0|>=1`, and put

    Z=R^(1/p),       D_R={xi:|xi-xi_0|<R/2}.

As long as `Xi` stays in `D_R`, its magnitude lies between `R/2` and
`3R/2`. During one flight set `eta=Z y`, `b=Xi/R`, and rescale elapsed
time by `tau=R^(sigma/p)u`. Then

    Eta_u/Z=y+b tau,
    lambda(Eta_u)du=a0 c_(d,sigma)|y+b tau|^sigma d tau,
    1/2<|b|<3/2.

Let `T` be the first baseline event time in this rescaled variable on
the infinite deterministic flight. Affine coercivity gives, uniformly
over `y` and these vectors `b`,

    P(T>v)
      =exp[-a0 c_(d,sigma) integral_0^v |y+b r|^sigma dr]
      <=exp(-c_0 v^p).                                (CMS7)

The ratio of endpoint to initial weight is at most `(1+2T)^gamma`.
Its expectation therefore satisfies

    E[W_Z(Eta_pre)/W_Z(eta_start)]
        <=1+C_flow gamma,              0<gamma<=gamma_0. (CMS8)

For example, dominate the derivative in `gamma` by
`log(1+2T)(1+2T)^gamma_0` and use the uniform tail CMS7. A finite
physical horizon only removes a nonnegative part of this first-event
integral. The fictitious infinite flight is used solely for its
deterministic baseline clock; it requires no extension of the actual
time-dependent coefficient beyond its time interval.

## CMS4. A contracting accepted-event Green operator

Let `K` be the substochastic transition operator from one accepted-event
state to the next, incorporating the entire baseline waiting time and
accepted mark, and discarding transitions whose landing spatial
frequency is outside `D_R`. Death and the terminal physical horizon
also terminate the chain. State includes physical time, so this is one
operator even when the rates are temporally inhomogeneous.

Combining CMS4 and CMS8 before discarding any landing states gives

    K W_Z <= kappa W_Z,
    kappa=q(1+C_mark gamma)(1+C_flow gamma).             (CMS9)

For every fixed `q<1`, choose `gamma` as in CMS2 small enough that
`kappa<1`. This is possible because the right side tends to `q` as
`gamma` decreases to zero. For `q=0`, there are no accepted events and
the free characteristic satisfies the stronger exponential bound.

The contraction is for the complete event, not merely the normalized
mark row. Paying the waiting-time change of the velocity weight is
essential. It is uniform over all spatial states in `D_R`, all velocity
frequencies, all physical times, and the original single family `mu`.

## CMS5. The exit event is paid by a fractional spatial-write moment

Put `b=gamma/a`, so `0<b<1`. By CMS1,

    |n|^b <= C_g^b(1+|m|)^gamma <= C(1+|m|^gamma).

CMS6 consequently implies, at a pre-event frequency,

    integral |n|^b B_(s,eta)(dn,dm)
        <= Cq(1+|eta|^gamma)
        <= C Z^gamma W_Z(eta).

After integrating its preceding free flight using CMS8, the expected
reward `|n|^b` of the next accepted write is at most
`C Z^gamma W_Z(eta_start)`. Count it as zero if death or the physical
horizon comes first. Crucially, this reward includes a write that exits
`D_R`; no post-exit velocity or spatial bound is being imposed.

Iterating only the preceding transitions that stay in `D_R` and using
CMS9 yields the exact Green reward estimate

    E sum_(accepted writes through first exit) |n_i|^b
       <= C Z^gamma sum_(k>=0) (K^k W_Z)(initial)
       <= C Z^gamma W_Z(eta_initial)/(1-kappa).          (CMS10)

If the chain dies or reaches the horizon before exit, the sum is stopped
there. Nonnegative finite-history sums and monotone convergence justify
the infinite series. At the spatial trace, `eta_initial=0` and `W_Z=1`.

On exiting `D_R`, the total accumulated spatial write has magnitude at
least `R/2`. Since `b<=1`,

    (R/2)^b <= |sum_i n_i|^b <= sum_i |n_i|^b.

Therefore CMS10 proves

    P(exit D_R before death or horizon)
        <= C R^(-b) Z^gamma
        = C R^[-gamma(1/a-1/p)].                        (CMS11)

This step allows repetitions, signs, arbitrary cancellations, dense
packets, and arbitrarily high amplifying velocity writes. It uses no
independence between accepted marks and no ordering of their scales.

## CMS6. Finish and precise limitation

Survival without exiting `D_R` keeps `|Xi|>=R/2` on every free flight.
The already proved SRG3 estimate is

    P(survive H without exit)
       <=3 exp[-c(1-q)a0^(1/p) H R^(sigma/p)].

Adding CMS11 proves CMS3. At a general terminal velocity frequency the
same proof multiplies its polynomial term by
`(1+|eta_initial|/R^(1/p))^gamma`; the spatial-trace statement takes this
factor equal to one.

The proof keeps the actual common mark law and its coupling between
spatial and velocity writes. Calibration is what provides a normalized
small positive velocity moment, and `a<p` is what turns that moment
into a favorable spatial-reset exponent. It does not provide arbitrary
polynomial decay, a density when the resulting power is too small,
or a bound for arbitrary uncalibrated Fourier packets. No conclusion
about phase-space absolute continuity or velocity smoothness is made.
