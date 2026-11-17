# Matched annular descendants have a fixed-law Borel trace

Date: 2026-11-17 UTC. Author: `/root/material_time`.
Identifier: **MAT28**, version 2.
Status: proposed complete auxiliary trace theorem and native scope diagnostic;
independent audit requested. The unrestricted target remains unresolved.

RCD27's recent-count loss is uniform on a genuine small-annulus/age
diagonal: the lower channel has rate a_r comparable to r^(-sigma), so
choose h_r=c/a_r. Both the PRE-jump source and the ordinary descendant
then have uniform domination by one fixed ordinary occupation. Their
nearby phase points consequently agree asymptotically on every fixed
bounded Borel test. For a spatial test the pre- and post-jump source
positions coincide. A POST-jump phase trace remains false, even for
actual full stable rows, as the inherited AVS example shows.

## 1. Genuine marked lower channels and one unchanged law

Let (X,V,I) be an existing conservative kinetic law on [0,H], with
X'=V, immutable initial bit I, no continuous velocity martingale,
zero symmetric-truncation drift, and predictable increment-even row

    lambda<=q_t(w)=q_t(-w)<=Lambda,
    nu(dw)=|w|^(-d-sigma)dw,      0<sigma<2.             (MAT1)

Retained history is allowed. The initial probability law is arbitrary;
no moment is assumed. Write Z_t=(X_t,V_t,I) and

    m(dt,dz)=dt Law(Z_t)(dz).

For 0<r<1, let A_r={r<|w|<2r}. Independently mark each actual jump
in A_r with probability lambda/q_t(w), using a fresh independent
uniform at that jump. The selected genuine channel has deterministic
compensator

    lambda 1_(A_r)(w)nu(dw)dt,
    a_r=lambda nu(A_r)=c_(d,sigma)lambda r^(-sigma),
    pi_r(dw)=1_(A_r)(w)nu(dw)/nu(A_r).                 (MAT2)

The original paths and full future law are unchanged. The selected
count N^r has Poisson increments of mean a_r times elapsed time,
also after conditioning on the initial bit. This follows from the
deterministic compensator and its exponential counting martingale.
No independence from the residual FUTURE dynamics is asserted.

Fix once and for all c>0 and put h=h_r=c/a_r. Restrict to small r
so h<=H. All marked descendants use the actual future after their
actual marked event. In the absence of a phase Markov property this
means the actual post-event conditional law with its complete history;
no phase-only continuation kernel is invented.

## 2. Exact coupled recent-source and endpoint measure

Let S run over the selected event times. Define the finite coupling
Pi_r by the actual sample-path formula

    int G dPi_r
      =(1/(a_r h)) E sum_(S<=H) int_0^(min(h,H-S))
          G(S,Z_(S-),Z_S,S+u,Z_(S+u)) du.              (MAT3)

The position and bit coordinates of Z_(S-) and Z_S agree. A value at
u=0 does not affect this ordinary-age integral; no actual receiving
velocity is clipped or replaced. The three relevant marginals are:

    pre-source:  w_h(s) m(ds,dz),
    post-source: w_h(s) ds int Law(Z_(s-))(dz)pi_r(dw)
                                      delta_(x,v+w,I),
    endpoint:    D_r=k_r m,
    w_h(s)=min(h,H-s)/h,
    k_r(t,z)=E[N_t^r-N_(t-h)_+^r | t,Z_t=z]/(a_r h).   (MAT4)

The source formulas follow by predictable compensation. The endpoint
formula follows by reversing the order of the age integral: every
endpoint at time t is counted once for each qualifying selected event
in ((t-h)_+,t]. It uses actual chronology, with all later selected
and residual jumps retained. The total coupling mass is

    Pi_r(1)=H-h/2.                                    (MAT5)

For every fixed 1<p<infinity, conditional Jensen and Poisson moments
give

    int k_r^p dm
       <=H c^(-p) E[Poisson(c)^p]
       <=C_p H[1+c^(1-p)].                            (MAT6)

This is uniform in r. It is exactly the RCD27 bound on the diagonal
a_r h=c. Neither the post-source marginal nor an arbitrary receiving
phase measure is claimed dominated by m.

### Many actual recent marks give total-variation convergence

There is a further exact regime. Let c=c_r tend to infinity while
h_r=c_r/a_r tends to zero, for example c_r=r^(-sigma/2). For t>=h_r,
conditional Jensen and the Poisson variance yield

    E[|k_r(t,Z_t)-1|^2]<=1/c_r.

The mean of k_r on 0<=t<h_r is t/h_r, so that strip has L1 error at
most 3h_r/2. Consequently

    ||D_r-m||_TV<=H/sqrt(c_r)+3h_r/2 ->0,
    ||w_(h_r)m-m||_TV=h_r/2 ->0.                      (MAT6a)

Thus both endpoint and PRE-source marginals converge in total variation
to the SAME ordinary occupation, with an explicit rate. The full
matched coupling is still the actual counted-event coupling MAT3.
MAT6 is uniform for c_r>=1, and the proof of MAT8--10 only requires
h_r->0 and that uniform Lp bound. Therefore its fixed bounded Borel
trace persists in this regime.

Marginal total-variation convergence does not bound the coupling
increment uniformly over varying tests F_r: even couplings with exactly
equal marginals can move rapidly oscillating tests. The ordinary
velocity fluctuation scale is now h_r^(1/sigma), comparable to
r c_r^(1/sigma), which is larger than the selected single kick r.
No stronger scaled normal trace is inferred from MAT6a.

## 3. The pre-source and endpoint approach each other

Conditional on the actual post-event history at S, the full-row
maximal estimate from PTC gives

    P(sup_(0<=u<=h)|V_(S+u)-V_S|>epsilon | F_S)
       <=C h epsilon^(-sigma).                       (MAT7)

Use the interval available before H if it is shorter. The same bound
holds after an arbitrary stopping base time and retains all actual
small and large jumps. Since |V_S-V_(S-)|<=2r, for fixed epsilon>0
and r<epsilon/4, compensation of the selected events yields

    Pi_r(|V_endpoint-V_pre|>epsilon)
       <=C H h epsilon^(-sigma) ->0.                  (MAT8)

The analogous supremum version holds with the same proof. On the
event |V_pre|<=K and sup_(u<=h)|V_(S+u)-V_S|<=1,

    |X_endpoint-X_source|<=h(K+2r+1),
    |t_endpoint-t_source|<=h.

The pre-source marginal is bounded by m, so the complement
|V_pre|>K costs at most m(|V|>K), tending to zero as K grows. Fixing
K first and then letting r decrease proves

    (t_endpoint,Z_endpoint)-(t_source,Z_pre)
                   ->0 in Pi_r-measure,               (MAT9)

using the product metric with the unchanged discrete bit. This
requires only tightness of the fixed finite occupation measure, not
a velocity moment.

## 4. Fixed bounded Borel tests have a strong pre-source trace

For every fixed bounded Borel F on [0,H] times phase and the initial bit,

    int |F(t_endpoint,Z_endpoint)
                      -F(t_source,Z_pre)|dPi_r ->0.   (MAT10)

To prove this, choose p>1 and p'=p/(p-1). Continuous compactly
supported functions are dense in L^(p')(m), because m is a finite
Radon measure on a finite-dimensional Polish space. Approximate F by
a bounded continuous compactly supported F_delta, clipped to the
same supremum bound. The pre-source approximation error is bounded
by ||F-F_delta||_(L1(m)). By MAT6, the endpoint error is bounded by
C_(p,c,H)||F-F_delta||_(L^(p')(m)). Both are uniform in r. For fixed
F_delta, uniform continuity, MAT9, and the bounded mass MAT5 make
the difference of its two values tend to zero. Then send delta to zero.

In particular, for every fixed bounded Borel f(t,x,I),

    int |f(t_endpoint,X_endpoint,I)
                         -f(t_source,X_source,I)|dPi_r ->0. (MAT11)

Here X_source is both the pre- and post-jump position. This is an
actual spatial Borel zero-age trace on the matched small-annulus
diagonal. It is stronger than a weak path convergence statement because
the two exact domination bounds MAT4 and MAT6 are retained.

The law, its occupation m, and F are fixed in this theorem. There is
no uniform conclusion for a varying discontinuous decoder F_r or a
varying family of occupations without a separately uniform Lusin
approximation. No rate of convergence is asserted in MAT10--11.

## 5. Consequence for a fixed singular spatial carrier and normal field

Let A be any fixed Borel spacetime-position set, including a carrier
of the singular part of the fixed spatial occupation. Taking
f=1_A in MAT11 gives

    Pi_r(1_A(source)!=1_A(endpoint))->0.               (MAT12)

Thus a pre-source drawn from that carrier spends asymptotically all
of this normalized matched-age occupation on the SAME carrier,
up to the exact source/endpoint masses in MAT4. For every fixed
bounded Borel normal field n(t,x), MAT11 also gives

    int |n(endpoint)-n(source)|dPi_r ->0.              (MAT13)

This identifies what the matched high-activity channel does improve
over a fixed-rate reset followed by a normalized shrinking age: there
is no diverging count constant in this unscaled Borel comparison.

It does not contradict the inherited PSH/RMG singular-hyperplane
conclusion. The selected receiving normal-velocity perturbation has
size O(r). To compare that perturbation to the moving normal field,
one needs a scaled estimate of size o(r), with the actual velocity
weights and future noise retained. MAT13 is only o(1).

At h=c/a_r comparable to r^sigma, the residual velocity fluctuation
also has natural size O(r). Choosing a sufficiently small FIXED c can
make the probability of a prescribed larger fluctuation small, while
keeping MAT6 finite; it does not improve the Borel normal-field rate.
Taking h=o(r^sigma) instead makes a_r h tend to zero and restores
RCD's rare-count loss. No choice among these facts silently yields
the missing scaled normal trace.

## 6. A post-jump PHASE trace is false on the actual full stable class

AVS, at blob `5f78f1e140f75db3cb166590e10f0c04935012a6`, constructs an
actual original even stable law for every strict lambda<Lambda with
smooth compact initial product density h(x)g(v). Its velocity row is
autonomous, and its phase occupation on each positive interior strip
is carried by a fixed spacetime-velocity null set E. Its spatial
occupation is nevertheless smooth and bounded. This is an auxiliary
phase singularity, not a target counterexample.

For that same law, the marked lower annular receiver has full phase
density at each ordinary source time, by convolution of its prevelocity
law with pi_r and the independent smooth initial-position variable.
Consequently the post-source marginal in MAT4 assigns zero mass to E,
whereas the pre-source and ordinary endpoint marginals are carried by E.
Take F(t,x,v,I)=1_E(t,v) and, to avoid initial/time boundaries, restrict
source times to a fixed compact positive interior strip and retain only
ages whose endpoints stay in a slightly larger such strip. Then

    F(post-source)=0,       F(endpoint)=1

for Pi_r-almost every retained pair, and the retained pair mass tends
to the positive length of the source strip. Thus the analogue of
MAT10 with Z_pre replaced by Z_post fails by a fixed positive amount
even as r decreases to zero and MAT6 stays uniform.

This failure uses the actual full stable row and genuine marked jumps,
not KTO's drift-only construction or MTO's deterministic jump times.
It is fully compatible with MAT10 because the pre-source is carried
by E and the post-source need not be dominated by ordinary occupation.
It does not refute MAT11: jumps leave the spatial source coordinate
unchanged, and AVS's spatial occupation is smooth.

## Provenance and exact remaining use-point

Version 1 is preserved at
`../versions/material_matched_annular_descendant_borel_trace_v1.md`,
blob `9ece693cb7fd368fc735e388c5ce33d6cbcb8a82`. Version 2 adds MAT6a:
Poisson count concentration when the actual recent mean count tends
to infinity gives quantitative total-variation convergence of the two
marginals. `/root/receiving_exit` independently checked the extension
alongside the version-1 trace proof. Its limitation for varying tests
and for the O(r) normal spread is explicitly retained.

- RCD27, `research/2026-11-17-morning-continuation/notes/joint_current_reset_descendant_count_domination.md`,
  blob `634b1630e799b271a25884eb21637f2e7f4821bb`, with audit
  `3eb0fde6e87da38a19a2c74b6cac3741839f3e94`, supplies the exact
  counted-descendant identity and the rare-count bound.
- PTC, `research/2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, supplies the
  actual conditional maximal estimate used in MAT7.
- RMG, `research/2026-11-10-transport/notes/constant_reset_normal_moment_and_occupation_domination_gate.md`,
  blob `5188621b5668cbe3586ba082c7e684e6802cf3b1`, supplies the
  existing singular-hyperplane and source-normal-current scope.
- AVS, `research/2026-10-28-continuation/row_autonomous_velocity_singularity_smooth_space.md`,
  blob `5f78f1e140f75db3cb166590e10f0c04935012a6`, supplies the actual
  phase-singular law and smooth genuine receiver. Its full source was read.

These load-bearing sources were read rather than inferred from an index.
MAT28 adds the matched-rate uniform domination, its precise fixed-law
Borel pre-source trace, and the explicit phase/post-source limitation.
The remaining native task is an appropriately SCALED normal-field or
color-source comparison, or another communication mechanism. Neither
the fixed Borel trace nor the inherited hyperplane theorem supplies it.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
