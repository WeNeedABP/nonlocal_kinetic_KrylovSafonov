# An actual Palm-endpoint information gate for the accepted source

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: auxiliary reduction with proof; independent audit pending.
It applies to the actual reduced A/non-A construction assumed by RDG.
Its uniform information estimate remains OPEN for unrestricted rows.

## APG1. Keep the actual law, not a translated reference trajectory

Fix the COMPLETE non-A clock label `omega`, under which the A event
times are a rate-`kappa` Poisson process as in NAC/RDG. Endpoint marks
and future rows may be arbitrary admitted adapted functions of the
actual history. Let `Y_t` be the actual endpoint after the same fixed
current-velocity rational observation, with exact position. All
measures below are conditional on `omega`; the formulas remain true
with an extra common spatial blur, but no blur is required.

Let `P_t^omega` be the unweighted probability law of `Y_t`. Define
the exponentially weighted A count

    C_h(t)=sum_(A events r<=t) exp(-(t-r)/h),
    a_h(t)=E[C_h(t)|omega]=kappa h(1-exp(-t/h)).           (APG1)

For `t>0`, define the actual Palm-endpoint probability law

    Q_(h,t)^omega(B)
       =E[C_h(t)1_(Y_t in B)|omega]/a_h(t).              (APG2)

This is an actual weighted endpoint law. It does not presume a
strong pathwise solution map, any Markov property beyond the supplied
construction, or an independent Gaussian component of the endpoint.
It is absolutely continuous with respect to `P_t^omega` with density

    q/p=E[C_h(t)|omega,Y_t]/a_h(t).                     (APG3)

Campbell--Mecke interprets APG2 as a mixture of actual A-Palm endpoint
laws with age density proportional to `exp(-age/h)`. Under an adapted
state-dependent row, the inserted event recomputes the later dynamics.
Only in the additive case does it translate the original endpoint.

## APG2. All acceptance and W weights reduce to this one entropy

As in RDG, let the old endpoint measure use `G_t=2-W_t>=1` and
let the recent weight use accepted births satisfying
`0<=b_r<=W_(r-)/2<=1/2`. Then measurewise

    mu_t^omega>=P_t^omega,
    n_(h,t)^omega<=c_h(t)Q_(h,t)^omega,
    c_h(t)=a_h(t)/(2h)=(kappa/2)(1-exp(-t/h)).            (APG4)

These inequalities use the SAME actual endpoint on every sample.
They therefore require no insertion comparison and no independence
of the accepted birth from later history.

Using `x log_+(x/p)` increasing in `x>=0`, together with
`q log_-(q/p)<=p/e`, gives

    Ent(n_(h,t)^omega || mu_t^omega)
      <=c_h(t)[KL(Q_(h,t)^omega || P_t^omega)
                                  +1/e+log_+c_h(t)].   (APG5)

Here `Ent(n||m)=integral n log(dn/dm)` is the homogeneous
unnormalized entropy. The proof uses Radon--Nikodym derivatives on
the exact observed space; existence of Lebesgue phase densities is
unnecessary. Positivity from smoothing can alternatively establish
the same formula first, followed by data processing/martingale
approximation of the observation.

Consequently the one uniform estimate

    sup_(0<h<=1) integral_0^T dt E_omega[
       c_h(t) KL(Q_(h,t)^omega || P_t^omega)]<infinity   (APG6)

would bound RDG's accepted-source labeled entropy and exclude its
singular-source escape scenario. It does not need a direct upper
bound on the signed physical transport current. All acceptance
geometry and W weights have disappeared from the missing estimate;
the actual endpoint law and its response to an A event have not.

Conversely, RDG's source-escape package forces the expression inside
the supremum in APG6 to be unbounded along `h->0`, by APG5 and the
already proved divergence of its accepted-source entropy.

## APG3. Exact generic ceiling: logarithmic information about a rare event

Data processing applied to the whole history gives

    KL(Q_(h,t)^omega||P_t^omega)
       <= E[C_h(t)log C_h(t)|omega]/a_h(t)-log a_h(t).   (APG7)

Since `0<=C_h(t)<=N_A(t)`,

    C_h(t)log C_h(t)<=C_h(t)log_+N_A(t).

Ordinary Poisson Mecke, applied only to A times and the total count,
then yields

    E[C_h(t)log_+N_A(t)|omega]
       =a_h(t) E[log_+(1+N_A(t))]
       <=a_h(t) log(1+kappa t).

Thus every admitted actual row satisfies the finite bound

    KL(Q_(h,t)^omega||P_t^omega)
       <=log((1+kappa t)/[kappa h(1-exp(-t/h))]).         (APG8)

The right side is nonnegative because `a_h(t)<=kappa t`.
It is uniform in the non-A clock, the endpoint row, and any
observation. For positive physical time it is `log(1/h)+O(1)`.
Near `t=0`, multiplying by `c_h(t)<=kappa t/(2h)` makes it
integrable for each fixed h. The missing lower-ellipticity estimate
must improve this generic path-information ceiling after endpoint
observation; a finite channel alone cannot do that, as FAD proves.

## APG4. What the additive calibration settles and leaves open

SDE proves APG6 on every source band away from time zero by actual
Gaussian-shift relative entropy and inverse past-clock moments.
STE pays the accepted-source initial edge by shifting the rational
observation separately from the Gaussian spatial displacement. For
APG6 itself, use STE3--5 to bound `c_h KL` on `[delta,T]` and use
APG8 on `[0,delta]`: `[0,h]` costs `O(h log(1/h))`, and `[h,delta]`
costs `O(delta log(1/h))`. With `delta=h^beta`, the same uniform
bound follows. The accepted-weight cap alone must not be assigned
to the unweighted Palm count `C_h/(2h)`. Both arguments retain the
same non-A clock and allow arbitrary initial probabilities and
history-dependent acceptance. SDE7 additionally permits deterministic
time-dependent bounded Gaussian tilts through independent thinning.

For unrestricted rows, APG1--8 are still exact conditional on the
RDG A/non-A realization, but APG6 is open. The next concrete task is
to estimate actual Palm-endpoint information after the inserted A
event under subsequent lower-elliptic adapted dynamics. Replacing
that response by a translated prior would be precisely the invalid
step identified in SDE6, not a solution of APG6.
