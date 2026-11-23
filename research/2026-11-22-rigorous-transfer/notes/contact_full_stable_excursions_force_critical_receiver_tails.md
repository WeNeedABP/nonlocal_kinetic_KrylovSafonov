# Finite-mean stable excursions force critical receiving tails

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **SRT35-contact**.
Status: **proved auxiliary lemma; independent audit requested**.

This note distinguishes a genuine full stable excursion from a compact
barycentric contact reset. It applies to predictable, source-even rows,
without any continuity or Markov uniqueness premise. It does not prove
spatial communication or the kinetic target.

## 1. Full-row stopping theorem

Fix `d>=1`, `0<sigma<2`, and `0<lambda<=Lambda`. Let `V_s` be a
cadlag velocity process started at a deterministic `v_0`, with no
additional velocity drift, whose local martingale problem has generator

    L_s phi(v) = (1/2) int delta_w^2 phi(v) k_s(w) nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,
    k_s(w)=k_s(-w),       lambda<=k_s(w)<=Lambda.       (R1)

The row may depend predictably on the complete past and on other state
coordinates. Assume the usual jump realization or, equivalently for
the Fourier argument, the stopped martingale identities for bounded
smooth exponential tests. Let `tau` be a stopping time with

    0 < E tau < infinity.

The actual receiving state `V_tau` is retained, including any exit
overshoot. Then for every unit vector `e`,

    E |e.(V_tau-v_0)|^sigma = infinity.                (R2)

More quantitatively, there are structural constants `c,C>0` and a
finite radius `R_0`, possibly depending on the particular stopped law,
such that for all `R>=R_0`,

    E min{|e.(V_tau-v_0)|^sigma, R^sigma}
                  >= c lambda E tau log(R/R_0).       (R3)

No structural upper bound for `R_0` is asserted. In particular, a
nontrivial full stable excursion with finite mean duration cannot have
a bounded receiving increment or a receiving distribution with finite
second moment. If `sigma<=1`, it cannot even have a finite absolute
first receiving moment.

## 2. Fourier proof, including rough symbols

Let

    c_(d,sigma) = int (1-cos(w_1)) |w|^(-d-sigma)dw.

This number is finite and strictly positive. For each nonzero frequency
`xi`, source evenness gives the exact pointwise identity

    L_s exp(i xi.(v-v_0))
       = -a_s(xi) exp(i xi.(v-v_0)),
    a_s(xi) = int (1-cos(xi.w)) k_s(w)nu(dw),
    lambda c_(d,sigma)|xi|^sigma <= a_s(xi)
                    <= Lambda c_(d,sigma)|xi|^sigma.  (R4)

This uses every mark. The imaginary compensation vanishes by evenness;
no source-receiver symmetry or limit of the rough symbol is needed.

Apply stopped Dynkin to the real part of the exponential. The test is
bounded and its generator is uniformly bounded by `C|xi|^sigma`, so
`E tau<infinity` permits passage from bounded/localized stopping times
to the actual `tau`. It yields

    D(xi):=E[1-cos(xi.(V_tau-v_0))]
       =E int_0^tau a_s(xi) cos(xi.(V_s-v_0)) ds.      (R5)

Writing the cosine as `1-(1-cos)` and using both bounds in R4 gives

    D(xi)/|xi|^sigma
      >= lambda c_(d,sigma) E tau
        -Lambda c_(d,sigma)
             E int_0^tau [1-cos(xi.(V_s-v_0))] ds.    (R6)

The final integral tends to zero as `xi->0`, by dominated convergence
against the finite measure `1_(s<tau) ds dP`. Therefore

    liminf_(xi->0) D(xi)/|xi|^sigma
                    >=lambda c_(d,sigma) E tau>0.    (R7)

The corresponding limsup is at most `Lambda c_(d,sigma) E tau`.
The argument does not require `a_s(xi)/|xi|^sigma` to converge.

If the projection `Z=e.(V_tau-v_0)` had a finite sigma moment, then

    [1-cos(r Z)]/r^sigma -> 0,
    [1-cos(r Z)]/r^sigma <= C_sigma |Z|^sigma

would imply `D(r e)/r^sigma->0`, contradicting R7. This proves R2.
The strict inequality `sigma<2` is essential in the pointwise limit.
Brownian stopped excursions with bounded receivers are consequently
not contradicted.

For the logarithmic lower bound, R7 gives a small `r_0>0` with
`D(r e)>=c lambda E tau r^sigma` for all `0<r<=r_0`. Integrate this
inequality against `r^(-1-sigma)dr` from `1/R` to `r_0`. On the other
hand, the elementary split at `r=1/|Z|` gives

    int_(1/R)^r_0 [1-cos(r Z)] r^(-1-sigma)dr
                         <=C_sigma min{|Z|^sigma,R^sigma}.

Tonelli's theorem proves R3 with `R_0=1/r_0`, enlarging it if necessary.

## 3. The complete subcritical moment range remains available

Under the standard jump realization of R1, every `0<p<sigma` satisfies

    E sup_(s<=tau)|V_s-v_0|^p <= C_(d,sigma,p,Lambda)
                                                   (E tau)^(p/sigma). (R8)

For completeness, fix a radius `R>0` and split the velocity noise into
marks larger than `R/2` and the compensated martingale with smaller
marks. Source evenness eliminates the truncation drift. The expected
number of large marks before `tau` is at most
`C Lambda R^(-sigma) E tau`. The small-mark martingale has stopped
expected quadratic variation at most
`C Lambda R^(2-sigma) E tau`; the L2 maximal inequality therefore gives

    P(sup_(s<=tau)|V_s-v_0|>R)
                 <= min{1,C Lambda E tau R^(-sigma)}. (R9)

This argument counts a large mark at an exit as part of the stopping
event. Integrating the tail bound proves R8.

If `sigma>1`, choose `1<p<sigma`. R8 supplies uniform integrability of
the stopped velocity martingale and hence

    E V_tau=v_0.                                     (R10)

Thus the full receiver can be genuinely barycentric for `sigma>1`, but
its variance is nevertheless infinite. For `sigma<=1`, R2 rules out
absolute first integrability for every nontrivial finite-mean excursion;
one must use the compensated generator convention instead of an
ordinary barycentre. The subcritical coercive height powers `p<sigma`
used in the native construction remain compatible with R8.

## 4. Consequences for contact constructions

The compact quadratic-contact kernels in VCR/CMC and in the SCE/SNC
countertests have finite conditional variance. Except for the identity
kernel, none can be represented exactly by a full uniformly stable
excursion of finite expected duration. An approximation that samples a
stable excursion but erases its rare far receivers changes this fact
and changes the actual operator.

Conversely, a stable-obstacle/Snell construction with a favorable gain
`W+q E tau_aux` can still have a valid bounded-feature ledger even though
its actual receiving variance is infinite. Its natural clock and its
subcritical receiver moments are the appropriate resources. Quadratic
reset stress identities cannot be imported without their moment
premises. A true velocity-box exit retains a heavy-tailed overshoot,
which is consistent with every statement above.

The theorem is a full-tail result. A finite outer-annulus truncation
has a symbol of quadratic order at sufficiently low frequency, so R7
does not follow uniformly in that truncation. Any use after a finite
uniformization argument must first restore the full stable tails in
the actual law or explicitly retain the tail discrepancy. The lemma
does not by itself prove that the stable-obstacle route communicates
in physical space.
