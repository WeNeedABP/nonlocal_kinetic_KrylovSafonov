# The free fan passes subcritical mixed-fiber bounds but still defeats the vector endpoint

Date: 18 November 2026 UTC. Author: `/root/alternative`.
Identifier: **FME31**, version 1.
Status: proved diagnostic for a specified proposed operator input.
This is not an actual full-row law or a target counterexample.

FVK31, `alternative_velocity_marginal_endpoint_counterexample.md`,
blob `9682b58c2b28279eb5a478b70cda357ca2b556e7`, constructs a common
freely transported source for which the exact projected vector shell
operator has unbounded weak-L1 norm. This note tests the new OTF31
mixed time--velocity fiber norm against that same source. It identifies
exactly what that norm, by itself, cannot repair.

Use FVK's smooth probability densities `rho,g`, but translate the
support of `rho` by a sufficiently large integer multiple of `2pi`.
Then it is contained in a fixed positive velocity interval, bounded
away from zero. The translation preserves the lacunary cosine argument
on its positive plateau. On the fixed time strip `0<=t<=H`, put

    f_delta(t,x,v)=rho(x-tv)g_delta((1+t)v-x),
    g_delta(z)=delta^(-1)g(z/delta).                         (FME1)

For all sufficiently small `delta`, the whole source lies in one fixed
positive velocity band, and its position also lies in a compact interval
bounded away from zero. It has mass one at each time and satisfies
free transport. Its exact FVK Fourier cancellation and the weak-L1
growth of the shell sum are unchanged.

## 1. Uniform mixed energy below the graph threshold

Disintegrate `f_delta dt dx dv=dx eta_x^delta(dt,dv)`. For every

                    0<a, 0<b, a+b<1,

one has uniformly in `delta`

    integral dx integral integral |t-s|^(-a)|v-u|^(-b)
                    eta_x^delta(dt,dv)eta_x^delta(ds,du)<=C_(a,b).
                                                               (FME2)

Indeed use `z=(1+t)v-x`, so

    v=(x+z)/(1+t),
    eta_x^delta(dt,dv)
      =dt (1+t)^(-1)rho((x-tz)/(1+t))g_delta(z)dz,
                                                               (FME3)

with the last expression pushed forward by the displayed velocity map.
The `rho` and Jacobian factors are bounded. At the same spatial `x`,
the center curve `v_0(t)=x/(1+t)` has derivative bounded in absolute
value above and strictly away from zero, uniformly on the source
support. Therefore, for `|t-s|>=C delta`, all `|z|,|z'|<=delta`
satisfy `|v-u|>=c|t-s|`. For `|t-s|<C delta`, the density of the
affine difference `z/(1+t)-z'/(1+s)` is at most `C/delta` and has
support of length at most `C delta`. Since `b<1`,

    integral integral g_delta(z)g_delta(z') |v-u|^(-b) dz dz'
      <= C (|t-s|+delta)^(-b).                              (FME4)

This also follows on the small-lag range by integrating `|y|^(-b)`
over an interval of length `C delta`, allowing arbitrary translation.
The remaining time-pair integral is bounded by

    C integral_0^H h^(-a)(h+delta)^(-b)dh<=C_(a,b)

precisely for `a+b<1`. The spatial support has bounded length, proving
(FME2). Every signed or complex source weight of modulus at most one
inherits the same bound by total-variation domination. In particular
this holds uniformly for every one of FVK's mark-dependent cosine
weights and for any bounded combination before the shell operator.

At `delta=0` the time--velocity fiber is carried by the smooth curve
`v=x/(1+t)`. Its mixed energy diverges for `a+b>=1` on any positive
interior plateau. Thus the threshold in (FME2) is the actual graph
threshold, not an artifact of the upper estimate.

## 2. The complete short-interval SCV bound also passes when sigma<=1

For any deterministic interval `I` and any Borel graph `v=b(x)`,

    integral_I integral 1_{|v-b(x)|<=r} f_delta(t,x,v)dx dv dt
                       <=C min(|I|,r).                      (FME5)

The first bound is the mass at each time. For the second, the complete
time-erased phase density obeys

    integral_0^H f_delta(t,x,v)dt
      <= (||rho||_infinity/v) integral_R g_delta(z)dz<=C,

because `v` is bounded below and `z=(1+t)v-x`. The relevant `x` support
has bounded length, so every graph tube of width `r` has mass at most
`C r`. This estimate is uniform even when the graph is merely Borel.

For `0<sigma<=1`, `0<kappa_v<sigma`, and `0<h,r<=1`, the elementary
inequality

    min(h,r)<=r^kappa_v h^(1-kappa_v/sigma)                  (FME6)

follows by considering `r>=h` and `r<h`. Thus the free fan satisfies
the full unintegrated short-interval SCV tube bound in this range.
Its physical-time fibers after spatial disintegration have bounded
densities by FVK3, so they also satisfy OTF4 with every `kappa_t<=1`.
Every OTF-admissible mixed exponent pair

    a+b/sigma<kappa_t<1

then satisfies `a+b<1`, and (FME2) supplies the whole resulting family
of mixed estimates uniformly in the fan thickness.

For `sigma>1` this particular unintegrated bound fails. At an interior
time interval of length `h`, use the graph `b(x)=x/(1+t_mid)` and take
`delta=o(h)`, `r=C h`. The whole source lies in the graph tube, with
mass `h`, whereas the proposed SCV bound is
`C h^(1+kappa_v(1-1/sigma))=o(h)`. Consequently any use of SCV beyond
the mixed-energy compression can still distinguish this fan when
`sigma>1`; that stronger interval information must be retained.

## 3. Exact implication and limitation

FVK uses the same common source (FME1) on all disjoint mark shells,
with bounded increment-even multipliers
`B_j(t,x,v)=cos(n_j(x-tv))`. For a sufficiently thin choice of `delta`
after a finite shell block, its audited exact additive-kinetic output
has weak-L1 norm bounded below by `c sqrt(number of shells)` while
the source mass remains fixed. The bounds (FME2) and (FME5) remain
uniform in that choice.

Therefore a generic count-independent vector weak endpoint estimate
cannot follow solely from those source mixed energies in the range
`a+b<1`. For `sigma<=1`, even adding the entire SCV short-interval tube
family and the OTF time-fiber bounds does not suffice. A successful
actual-law estimate must use further information from the full jump
source equation, conditional forecast dispersion, or the complementary
native field; none of those is supplied by this freely transported
calibration. For `sigma>1`, the uncompressed SCV interval constraint
remains a possible input, and this note makes no counterclaim against
an estimate that genuinely uses it.

## 4. The natural AFH scale does not gain a factor from tube mass alone

There is also a direct quantitative check for the proposed insertion
of the SCV bound into AFH's existing dyadic lag estimate. A spatial
Fourier frequency `N=|xi|` has additive kinetic damping

    exp(-c N^sigma h^(1+sigma)),

at lag `h`. Its associated source velocity frequency is `N h`, so a
resonant velocity window has width `r=(N h)^(-1)`. The principal lag
and window are exactly

    h_N=N^(-sigma/(1+sigma)),
    r_N=N^(-1/(1+sigma))=h_N^(1/sigma).                   (FME7)

For a Borel spatial graph, SCV on a source interval of length `h`
supplies the relative tube factor

                min{1,(r/h^(1/sigma))^kappa_v}.         (FME8)

At (FME7) this factor equals one. For shorter lags it is again one;
for longer lags it decreases, but the displayed kinetic damping
already decays exponentially in `(h/h_N)^(1+sigma)`. Thus simply
multiplying AFH's dyadic critical-lag bound by the SCV mass factor
cannot improve its critical frequency exponent. This is a check of
that precise insertion, not an impossibility theorem for every use
of the full source equation.

For a time-varying resonant graph with
`sup_x |b(t,x)-b(t_0,x)|<=L h` on an interval of length `h`, freezing
it at `t_0` replaces `r` in (FME8) by `r+L h`. A spatially constant
graph `v=-tau/xi` does not incur that error, but its actual warmed
velocity concentration was already available before SCV. Treating
an arbitrarily rough coefficient weight as slowly varying in time,
or differentiating it to obtain a Fourier localization, is not
licensed by the actual-law hypotheses.

Any improvement from this route must therefore identify a cancellation
or a conditional source constraint beyond the scalar tube mass at the
natural lag--velocity scale. Neither the mixed-energy norm alone nor
this direct dyadic tube insertion supplies it.
