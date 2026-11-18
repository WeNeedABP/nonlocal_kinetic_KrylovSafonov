# Continuous threshold receivers for block-axis stable marks

18 November 2026. Claim BAC29 v2. Written auxiliary proof. The WMT28 continuous trace now covers every order. The large actual jump trace is a separate measure.

## The local assertion

Let a càdlàg velocity `V=(V_1,...,V_k)` with blocks of dimension d have only coordinate-axis jumps and no continuous martingale or radially compensated velocity drift. In block j assume its predictable increment compensator is

    q_j(t,w) |w|^(-d-sigma) dw dt,
    0<lambda_0<=q_j<=Lambda_0,    q_j(t,w)=q_j(t,-w).

Coefficients may depend on the complete past. Let `X'=V`. Suppose `f(t,X,V)` is locally C1 in (t,X), C2 in V, with continuous indicated derivatives. For `1<=sigma<2`, at first entrance into `{f>=a}` strictly before the finite horizon H, starting below a fixed level a, the probability of a hit continuous in V with `grad_V f!=0` is zero. The same holds after a stopping time. This assertion concerns the fixed classical process, with constants allowed to depend on its chart, the endpoints and k.

Fix an inner compact chart with positive margin to a larger chart and to the end of the observation strip. For some block j and unit direction e, suppose

    partial_(V_j,e) f>=b>0

on the larger chart. Countably many such chart pairs, using a coordinate vector with either sign, cover the regular set. All first derivatives used here and the velocity on the chart are bounded. Shrink the allowed initial distance D_* from the level whenever needed below.

At a stopping time S in the inner chart let `D=a-f(S)>0`, with `D<=D_*<=1`. Define T as the earlier of `S+theta D^sigma` and the exit time of V from the ball of radius rD about V_S. Choose first r, then theta small. Before T, the material/time variation and velocity variation imply

    |f(t,X_t,V_t)-f(S,X_S,V_S)| <= D/4.

Indeed the velocity perturbation costs at most the derivative bound times rD. Until exit, the bounded speed times the time increment controls the position perturbation. Since sigma>=1, `theta D^sigma<=theta D`. The same bound holds at left limits up to T. All pre-exit states remain in the larger chart; this uses its fixed margin and the choice of D_*.

Here is a uniform conditional lower bound on the time available. Splitting each block's jumps at radius rD/4, the chance of any larger jump in time ell is at most `C_k ell (rD)^(-sigma)`. The compensated smaller jumps have conditional expected quadratic variation at most `C_k ell (rD)^(2-sigma)`. The conditional martingale maximal inequality and the even-drift convention give

    Pr(sup_(S<=t<=S+ell)|V_t-V_S|>=rD | F_S)
        <= C_k ell (rD)^(-sigma).

Apply this with `ell=theta D^sigma`, choosing theta even smaller if necessary. Thus

    E[T-S | F_S] >= theta D^sigma/2.                 (1)

The estimate holds for the random D measurable at S by localization or the conditional jump-compensator proof just given.

Choose a small cone about e so that derivatives along all its unit vectors are at least b/2 throughout the larger chart. Fix L with `Lb/2>2` and `L>2r`. Every j-block mark in this cone with `L D<|w|<2L D` moves from a pre-exit state to a value `f>a` by the fundamental theorem of calculus. Decrease D_* so the whole line of integration remains in the larger chart. Such a mark also exits the original velocity ball, even from its edge. Let N count these marks in `(S,T]`. At most one occurs and its predictable rate before T is at least `c D^(-sigma)`, with a positive chart constant. The full true mark, including one that causes T, is counted. The conditional compensation formula and (1) yield

    Pr(N=1 | F_S) >= c theta/2 =: p_*>0.             (2)

Until this mark f stayed at least 3D/4 below a. Its occurrence therefore precludes a strictly sublevel first entrance to `{a-f<=D/2}`. No bound on the distribution of a jump onto tangential slices was used.

Starting in the inner chart, recurse at the actual first entrance to half the *current* distance. The next trial is counted only when that entrance is strictly below a and is again in the inner chart, with positive distance. On each continuation the distances shrink by at least two. At every trial (2) bounds the conditional probability of a continuation by `1-p_*`. The probability of n continuations is at most `(1-p_*)^n`. A continuous-velocity first hit staying in the inner chart during its final approach would have to realize infinitely many trials: it has positive distance before the hit and that distance tends to zero from the left. Overshooting several nominal dyadic levels at one jump never counts as several trials. Countably many chart pairs, times rational before the hit, time margins and starting distances cover all such continuous regular first hits strictly before the horizon. For a fixed horizon endpoint the averaged-level argument below also discards its single path value. This proves the local assertion, including the Cauchy order.

## From the local assertion to the actual WMT28 trace

For the averaged trace any nonzero velocity jump with scalar jump zero, or a velocity jump landing exactly on a level, matters for at most countably many levels on a path. Its expected Lebesgue-level integral is zero by Tonelli. This avoids asserting a fixed-level coarea estimate for a degenerate block slice. The previous assertion treats the remaining continuous-velocity hits. It also treats any individual surviving feature mask in WMT28: retain that fixed mask and its smooth field before the next mask change. The finitely many changes of mask on one product path have zero continuous record mass. Equivalently use a rational time inside each mask segment, extend the fixed-mask test and restrict to paths on which that mask lasts until the hit.

For completeness, these block laws have finite p-variation in velocity for each `max(sigma,1)<p<2`. The maximal inequality above at scale r gives a mean truncated waiting time at least `c r^sigma` for successive exits from the r-balls centered at their last exit points. Up to time H the expected number of such exits is at most `C_k(1+H r^(-sigma))`. Every partition increment larger than 2r contains one of those exits, up to an endpoint count. Dyadic summation bounds the fine p-variation since `sum_n 2^(-n(p-sigma))<infinity`. Coarse increments are almost surely finite on a compact time interval.

The deterministic critical-velocity bound CER28 §§6–7 now applies in dimension kd with no change to its hypotheses: for a smooth fixed-mask field at a record time with zero total velocity gradient its velocity variation on an interval is an error bounded by `C(osc_I V)^2`, and the transport error uses the modulus of the (t,X)-derivatives. Summing disjoint intervals and using p<2 makes that error vanish on the continuous record measure. Thus for `M_t=sup_(s<=t) f(s,X_s,V_s)`,

    1_{grad_V f=0} dM^c <= (T f)_+ dt,   T=partial_t+sum_j V_j.grad_(X_j).

At `sigma<1` the full velocity has finite variation and no continuous velocity part, so the same bound for *all* of dM^c follows directly from the chain rule. The level change of variables for monotone M now bounds the true continuous passage trace for every sigma in (0,2). The integral is first for bounded nonnegative weights, then by monotone convergence whenever the right side is finite.

Apply this result to the WMT28 smooth multiaffine correct majority F with `f=1-F`. For `a` uniform on `[eta,2eta]`, excluding initially crossed levels, the average of any genuine nonnegative future submartingale test X over continuous first-passage receivers obeys

    (1/eta) int_eta^(2eta) E[X_(tau_a) 1_continuous] da
       <= (r_c/eta) E int_0^(tau_(2eta)) X_s dK_F(s)
       <= 4 r_c m Ent(X_H/m)+2 r_c m epsilon_F/eta,     (3)

where `r_c=Lambda/(q_hi-Lambda)`, `m=E X_H>0`, `epsilon_F=E[1-F(0)]`, and `Ent(X_H/m)=E[(X_H/m)log(X_H/m)]`. At a time after an earlier first record of size 2eta, no first continuous receiver in the averaging interval can occur. WMT7 supplies the pointwise transport-to-compensator ratio before this upper stop. NTE28 then uses the same continuous increasing compensator, with conditional remaining mean at most 2eta and total mean at most epsilon_F. The law, full underlying population, priors, terminal test and any PKC discount keep their original meanings. No fixed-level assertion about jumps landing in degenerate slices is needed for (3).

## Scope and sources

This proves the previously conditional continuous block-axis trace in WMT28 §5. Formula (2) gives a local positive overshoot probability for a *regular classical chart*, with constants depending on its gradients. It supplies no uniform communication bound for the original PDE, no estimate on jump-receiver weights, and no resolution of the target.

- WMT28 v1, source `d53fb1fad0f5fce5ca4c6171c3bc80e47e921df7`, audit `bb996fc12a2693d11c46e8b5879490d685a61e4a`.
- CER28 v2, source `dcda0c75f8512eb971da623f66c1991f7c859f76`, audit `0a3cf6029f468403e43862671eb2816b9d5d95da`. Only its deterministic critical-record and level disintegration arguments are used for block axes.
- NTE28 v1, source `2e852ea208ba6e584b5c29e85033314994668c4b`, audit `cfdbcecfec60f254428c8c370537469af421314d`.
