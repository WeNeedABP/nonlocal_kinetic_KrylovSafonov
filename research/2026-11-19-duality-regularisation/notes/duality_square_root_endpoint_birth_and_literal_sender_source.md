# Square-root endpoint births: finite mass, finite energy, and the literal sender correction

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: an exact single-bridge source identity and its actual-mark summation criterion. It is not a complete kinetic communication estimate. In particular, the signed sender correction for an existing native feature is retained rather than declared to be free.

## 1. Inputs and normalization

Use one of the SAME actual Stein bridges from SDR, `research/2026-10-30-second-window/bridge_actual_stein_dilation_realization.md`, blob `ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4`, with the complete actual-clock chronology in SLC, blob `0ac7846692123919dd33a0fde7ac3a9e86608b18`. Both complete sources were read in this window. The complete endpoint-weighted predecessor EWB, `root_endpoint_weighted_bridge_flux.md`, blob `816b4fbec12fe4f69799c8a035574a5f46948465`, already retains literal endpoint births and their linear-weight flux. The present observation uses its square-root martingale instead.

Condition on the actual incoming history and current clock size `q`. Let `W_s`, `0<=s<=1`, be the actual continuous auxiliary bridge, starting at zero and ending with the actual current-mark distribution. Its generator is `(1/2) C_s:D^2`, with `C_s=q tau_s`; its marginal density `p_s` satisfies

    div(C_s p_s)=-W p_s/s.                                  (B1)

The structural matrix bounds on this bridge, its Markov realization, and its complete-clock conditioning are those of the cited sources. The variable `s` is operational fraction within the SAME physical jump. An interior operational source is not a physical source inserted before that jump.

Let `0<=b<=1` be an endpoint acceptance variable, measurable at the completed current endpoint. It may depend on that endpoint and the conditioned history. Define

    h_s=E[sqrt(b)|W_s, incoming history, current bridge data],
    f_s=p_s h_s^2,
    J_s=p_s h_s C_s grad h_s,
    B_s=p_s |grad h_s|_(C_s)^2.                             (B2)

Here `b` is measurable in the completed endpoint state and the already conditioned history. That premise is necessary for `h_1^2=b`. If an application instead has an additional endpoint revelation, replace `h_1` by `E[sqrt(b)|W_1, conditioned history]` and retain the additional nonnegative endpoint source `p_1 Var(sqrt(b)|W_1, conditioned history)`. The interior formulas below then use the variance of this conditional endpoint square root; adding the endpoint source restores total accepted mass `E b`. The identities B4 and B8 are stated for the endpoint-measurable case, which suffices for native receiver features.

## 2. Exact flux and total birth mass

The backward equation for `h` and the forward equation for `p` give

    partial_s f_s
       =-(1/(2s)) div(W f_s)-div J_s+B_s.                    (B3)

The coefficient of `J_s` is one. To verify it, first write

    partial_s(p h^2)=A_s^*(p h^2)
                       -2 div(p h C_s grad h)
                       +p |grad h|_(C_s)^2,

then use B1 inside `A_s^*=(1/2) div div(C_s .)`. One of the two gradient currents is returned by that substitution, leaving precisely B3. The density source `B_s` is nonnegative.

At the left and right endpoints,

    f_0=(E sqrt(b))^2 delta_0,
    f_1=p_1 b,
    int_0^1 int B_s ds=E b-(E sqrt(b))^2.                    (B4)

The last identity is also the quadratic variation identity for the bounded bridge martingale `h_s`. Thus an accepted endpoint birth can be represented by a left endpoint birth of mass `(E sqrt(b))^2`, plus the genuine positive interior births `B_s`. Their TOTAL mass is exactly

    (E sqrt(b))^2+int B=E b.                                (B5)

There is no `E b log(1/E b)` loss in B5. This statement concerns this source representation and its quadratic energy, not the forward relative entropy of the terminal Doob law.

## 3. Correct-carrier energy and observations

The structural upper bound `C_s<=C q I` yields

    |J_s|^2/f_s<=p_s |C_s grad h_s|^2
                      <=C q B_s.                           (B6)

Zero-density expressions use their continuous zero convention. Every common observation channel preserves the corresponding inequality by conditional Cauchy–Schwarz. For two accepted populations the centered homogeneous Brier current is bounded by the sum of their own-carrier energies, so the sum of B6 remains the correct carrier even when the total accepted density is arbitrarily small.

The within-current covariance is paid by W4 and W8 of `challenge_quadratic_weighted_stein_currents.md`, blob `3ae3d26ac5e716c49ea0f886889981985a5e7a92`, completely read and independently audited at `4ea7308dd8118dad53bef43d0829173db7f479f2`. It gives, with its stated actual bridge/fraction normalization,

    total within-current energy
           <=C Var(sqrt(b))<=C E b.                         (B7)

The same variance pays `int B` in B4 and the integrated added-current energy in B6. These are quadratic/own-carrier estimates, not a replacement of a reverse entropy by a forward entropy.

The concave homogeneous two-population Brier risk has partial derivatives between zero and one. Consequently the entire positive left/interior source contributes at most its total accepted birth mass B5 to an upper Fisher ledger. A literal negative source is charged with its true sign or, if only an absolute estimate is used, by its total variation.

## 4. When an actual sender feature is available

Suppose the current mark belongs to an EXISTING native feature, with sender value `a` in `[0,1]` and receiver value `b`. Then

    Var(sqrt(b))
       <=E[(sqrt(b)-sqrt(a))^2]
       <=E[b-a-a log(b/a)].                                (B8)

The last expression has its lower-semicontinuous endpoint meaning. It is the native reverse-capacity integrand. The first inequality is the minimizing property of the mean; the second follows from `z-1-log z>=0` with `z=sqrt(b/a)`. Thus the interpolation energy may be much smaller than `E b` and can be charged to the actual receiving reverse capacity.

However the old sender mass is `a`, whereas the left mass in B4 is `(E sqrt(b))^2`. The literal left endpoint correction is

    sigma_left=[(E sqrt(b))^2-a] delta_0
              =[E(b-a)-Var(sqrt(b))] delta_0.               (B9)

Adding the interior positive mass recovers exactly `E(b-a)`. The variance part in B9 is favorable, but the remaining conditional native drift `E(b-a)` is not bounded in absolute value by B8. For example a deterministic small positive change of the feature has first-order drift and only second-order reverse capacity. Its physical transport/source cancellation must therefore be retained in a complete native ledger. B8 alone does not license replacing the incoming original feature by the bridge left mass for free.

## 5. Actual-history summation and limits

For a newly accepted cohort, suppose the total expected accepted endpoint birth mass, summed over actual original marks and their actual Palm histories, is finite. Multiply B2–B7 by any nonnegative predictable birth weight and integrate over those histories. Then all positive birth masses and own-carrier quadratic energies are finite and bounded by a structural constant times that SAME actual accepted mass. The underlying base channel may have infinite activity. No finite total base mark rate is required, and no normalization by the rare accepted mass occurs.

For an existing native feature use B8 instead when its actual reverse capacity is integrable, but retain B9 and the genuine original source law. At finite native stages every identity can first be proved on finite mark selections. Passing to the full original law uses nonnegative limits for the quadratic/source terms and the declared finite signed-source limit for B9; it does not replace the original process by a truncated one.

The logarithmic current weights in `challenge_logarithmic_clock_weighted_feature_freezing.md`, blob `7550048d9589a9076fed0208ce08f53d25b799b0`, can additionally pay weighted sums of the actual root-jump capacity through their optional-process higher-moment argument. This does not by itself estimate the signed source B9 or justify changing the physical source carrier.

The useful new interface is therefore precise: accepted endpoint births admit a quadratic bridge whose TOTAL positive operational source is their accepted mass, while existing native populations admit a smaller reverse-capacity energy budget plus the explicit literal sender correction. A full signed-cohort characteristic theorem must still match those sources at its actual boundaries.
