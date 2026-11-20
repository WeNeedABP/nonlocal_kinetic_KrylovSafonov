# Uniform ball reachability and a separate-own-row native gate

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: auxiliary quantitative specialization and conditional native gate; independent audit requested. The support mechanism is inherited and reconstructed below. The new interface is that a fixed-radius separation of the two **envelope** low sets makes open-ball reachability sufficient, even for two different own rows. No arbitrary-Borel overlap or successful final parameter choice is claimed.

## 1. Provenance and the exact distinction

The full historical COR source and audit were read:

- `../../2026-11-15-continuation/notes/alternate_spatial_columns_and_actual_reachability_force_colored_overlap.md`, `3d17ea88e389a9af4124d16c2ca9294b9ff7e42a`;
- its audit `823abfd7646a8e077cb5c11af0da9d6ff96b3cc2`.

COR already conditions on the complete large **upper-proposal** configuration and controls the remaining small martingale conditionally. The full PBO source `../../2026-10-30-window/cutoff_polynomial_terminal_open_box_support.md`, `5df855a7c457bcaa7dc56f69e56139f3951b4044`, and audit `2f89684ef0f60cac547691faa456b064bbc3ffe0` were also read. PBO already proves polynomial full-phase open-box support for arbitrary existing predictable stable laws by a short three-impulse construction. AJS `c7761ef94efc1f0a1952a82d8d8e441931441966` and its audit `b0a30a3c1d00b4090c2d5929433e40a31970e75e` improve the spatial-only support exponent.

None of those support facts is claimed as new here. The two-jump calculation below records an explicit small-horizon bound for the present actual finite-proposal rows. It then uses the fixed full-phase envelope geometry, rather than an unregularized measurable decoder. This is why the old warning that open support alone does not give Borel overlap is respected.

Current source inputs read completely:

- static metric and linear cap: `mollification_static_metric_one_sided_retention.md`, v2 `a58053936244ec28ab656f8e226518220c6d3d8b`, independently reviewed at `600dde34da6cbd76dd0e8e7f96c37d2f62f762f3`;
- same-row source passage `1a8d2f565af07108adc231acdea6e15f523a0f61`, reviewed at `e7e33c614041335970267ab7a6c159581aebb565`;
- stopped whole-reserve Bihari source `95bb324da3eef74d28c36e868023ae8310b75be7`, reviewed at `5b3e815acceab836813be95b892a0d9b46ece7ce`.

## 2. An explicit two-jump endpoint bound

Let `0<ell<=u`, `0<sigma<2`, and `nu(dw)=|w|^(-d-sigma)dw`. Work with an actual conservative even-row kinetic law

`X_t=x_0+int_0^t V_s ds`,

whose multiplier q is in `[ell,u]`. For this proof assume the law has the explicit nonanticipating finite-proposal realization from the one-sided construction: there is a deterministic even rho with

`0<=u-q<=rho<=u-ell`, `int_0^T int rho nu dt<infinity`.       (R1)

This includes the static own-envelope rows through their complete horizon, and the focusing rows on every fixed preterminal horizon. No bound on the integral in R1 enters the estimate below.

Fix `R>=1`, `0<T<=1`, and `0<delta<=min(1,R/8)`. Suppose

`|x_0|+|v_0|<=R`.

Choose one fixed unit vector e_1 and the common target

`z_*=(4R e_1,0)`.

There are constants c,C depending only on d,sigma such that, with

`r_0=min(delta/16, [delta^2/(C u T)]^(1/(2-sigma)))`,       (R2)

the actual endpoint obeys

`P_q(|(X_T,V_T)-z_*|<delta)`

`  >= p(T,delta,R)`

`  :=c ell^2 delta^(2d) R^(-2d-2sigma)`

`       *T^(d+2sigma+2) exp[-C u T r_0^(-sigma)]`.         (R3)

The same bound holds conditionally from a retained deterministic-time restart on the displayed compact initial event. Constants are independent of q, its coefficient regularity, the selector parameter, and the integral in R1.

### 2.1 Independent driving split, without changing the law

The R1 construction uses the additive deterministic row `k_*=u-rho>=ell` and a finite independent proposal measure of intensity rho. Realize their union as one upper-u Poisson random measure on `(t,w,xi)`, `0<xi<u`. Marks with `xi<=k_*(t,w)` are always accepted, and marks above that level are accepted precisely when `xi<=q(t,Z_(t-),w)`. The finitely many latter proposals make this a nonanticipating measurable construction from its independent drivers. It is the existing actual law, not a new row.

Split these driving marks at `|w|=r_0`. Conditional on the complete large upper-proposal configuration, the small driving noises retain their independent laws. The small accepted component is consequently still a compensated martingale in the small-noise filtration, with the large configuration fixed as a parameter. Its predictable bracket satisfies

`E[|M_T|^2 | large configuration] <= C u T r_0^(2-sigma)`. (R4)

All bounded symmetric-annulus compensation vanishes by evenness. No full-tail first moment or unproved independence of the residual path from the selected marks is used.

### 2.2 Two prescribed accepted marks

Take time windows

`I_1=[T/4,T/3]`, `I_2=[2T/3,3T/4]`.

For fixed `s_j in I_j`, the ideal endpoint map is

`x_id=x_0+Tv_0+(T-s_1)w_1+(T-s_2)w_2`,

`v_id=v_0+w_1+w_2`.                                    (R5)

Its absolute Jacobian from `(w_1,w_2)` to `(x_id,v_id)` is `(s_2-s_1)^d`, comparable to `T^d`. Let Omega be the preimage of

`|x_id-4R e_1|<delta/4`, `|v_id|<delta/4`.

Then

`|Omega| >= c delta^(2d) T^(-d)`.                       (R6)

At the exact centre,

`w_1=(4R e_1-x_0-s_2v_0)/(s_2-s_1)`, `w_2=-v_0-w_1`.

The numerator of w_1 has norm between 3R and 5R, while `T/3<=s_2-s_1<=T/2`. The endpoint perturbations defining Omega change each mark by at most `C delta/T`. Decreasing the harmless target-ball constants if necessary, every mark in Omega therefore satisfies

`c R/T <= |w_j| <= C R/T`, and in particular `|w_j|>r_0`. (R7)

Force exactly one upper proposal in each time window, both with `xi<=ell` and the pair of marks in Omega, and no other proposal with `|w|>r_0` on `[0,T]`. These two marks are accepted at every departure state. The Poisson formula, R6, and the lower stable density on R7 give probability at least

`c ell^2 delta^(2d) R^(-2d-2sigma) T^(d+2sigma+2)`

`                         *exp[-C u T r_0^(-sigma)]`.   (R8)

The ordering of the disjoint time windows removes any factorial ambiguity. The exponent of T comes from two time integrations, the `T^(-d)` endpoint Jacobian, and two stable mark densities of order `T^(d+sigma)`.

### 2.3 The small-noise success is relative to that same event

Conditional Doob applied to R4 and the choice R2 gives

`P(sup_(t<=T)|M_t|<=delta/8 | large configuration)>=1/2`, (R9)

after fixing C in R2. On the event in R8 the complete actual path is

`V_t=v_0+w_1 1_(t>=s_1)+w_2 1_(t>=s_2)+M_t`.

The position error from M is at most `T sup|M|<=delta/8`. Combining it with the ideal endpoint margins puts the actual phase endpoint inside the delta ball. Multiplying R8 by the conditional factor in R9 proves R3.

This multiplication is essential. An unconditional small-noise error subtracted from the rare two-jump event would not prove R3. Every unselected original receiver remains in the law; the no-other-large-mark restriction is only one positive event of that complete law.

## 3. Uniform-radius exclusion for opposite own-envelope low points

Use the two guarded fixed-stage native fields `g_(i,j)>=0`, with their original receiving values. Retain the same-time native cross comparison on the fixed contact compact:

`g_(0,j)(a)+g_(1,j)(b)`

` >=[2 exp(-c_delta alpha)-1-d0(a,b)^alpha-2delta_j]/alpha`

`                                      -C_B |a-b|`.     (R10)

This is the native sum bound plus the individual difference modulus, with the guard increment and classical approximation error included. It is the exact comparison used in the static source note; it is not asserted for arbitrary two nonnegative fields.

Fix a height h>0 and choose L such that

`gamma_*:=L-2c_delta-2h-C_B exp(-L)>0`.                  (R11)

Use the static matrix

`H=Q diag(I,(1+T^2)I)`

and the two OWN envelopes, without taking their minimum,

`U_i(t,Y,V)=inf_(A,v) [g_(i,j)(t,A-cv,v)+xi^T H xi]`,

`xi=(Y-A,V-v)`, `c=T-t`.                              (R12)

There are structural geometric constants such that the choices

`Q>=C h exp(2(1+sigma)L)`,

`0<delta<=c exp(-(1+sigma)L)`                         (R13)

have the following property. At any common time in `[0,T]`, any physical phase ball of radius delta contains low points of **at most one** of the sets

`{U_0<h}`, `{U_1<h}`.                                (R14)

To check this, each low contact has penalty at most h, hence original velocity and position displacements from its actual centre at most `C sqrt(h/Q)`. Two centres in one delta ball therefore have original contacts with Euclidean distance at most `2delta+C sqrt(h/Q)`. For distances below one, conversion to the saved kinetic gauge gives

`d0(a,b)<=C[delta+sqrt(h/Q)]^(1/(1+sigma))<=exp(-L)`.

The Euclidean distance is also at most exp(-L), after the same fixed constants are chosen. Substitution in R10 and the prescribed limit order (j large at each fixed sufficiently small alpha) makes its right side exceed `2h+gamma_*/2`. Two field heights at most h cannot satisfy this inequality. This proves R14. Near-minimizers give the same argument if a minimum has not yet been selected.

This is stronger than disjointness at one output: it is a uniform spatial-and-velocity neighbourhood exclusion. It holds before any terminal focusing limit. It is precisely the additional regularity missing for an arbitrary Borel decoder.

## 4. Use two own rows; no common component or colour-flip estimate

Apply the static linear cap and one-sided source construction SEPARATELY to each U_i:

`F_i=min(U_i+Sc,M)`, `M>h+ST`,

and select its own q_i with one constant `e>0`. Both rows remain in the same `[ell,u]`, although they need not agree. Each satisfies R1 on the whole horizon. Their own births have `F_i(0)=ST` in the exact native limit; at finite j retain the actual nonnegative birth error.

The source theorem gives, with `K_*=sup ||J_c^T H J_c||`,

`E_(q_i) F_i(T) <= B(e)`,

`B(e)=[(ST)^(sigma/2)+C K_*^(sigma/2)e^(1-sigma/2)T]^(2/sigma)`.

The alternative multiplicative bound may also be retained if smaller. The same proof keeps the whole reserve, but no reserve-to-flip step is needed for the present conclusion.

Choose R to contain the two original birth phases and take the single target ball from R3. By R14 at least one index i has **no** point of `{U_i(T)<h}` anywhere in that ball. For that index,

`E_(q_i) F_i(T) >=h P_(q_i)(Z_T in B_delta(z_*))>=h p(T,delta,R)`.

Consequently every such native configuration obeys the necessary source bound

`B(e)>=h p(T,delta,R)`.                              (R15)

There is no factor two, because one of the two entire ball events is a height failure. The two rows may differ. No common endpoint submeasure, phase density comparison, own-colour path retention, or tag-flip compensator is used in R15.

The constants in R3 are independent of e. Hence e can be chosen arbitrarily small AFTER all geometric and source parameters are fixed. At fixed alpha the classical approximation is then passed in its declared order. This yields the simpler sufficient contradiction criterion

`                       ST<h p(T,delta,R).`             (R16)

Strictness allows e and the classical birth/source errors to be chosen subsequently without using a limiting arbitrary-row law. One only uses the actual finite-proposal laws at each positive e.

## 5. Exact remaining quantitative obligation

R16 removes the inverse-power proposal clock and the immutable-colour flip term from the available certificate. It does not prove that the remaining inequality can be made strict.

For fixed h,L,delta,R and small T with `T delta^(-sigma)` bounded, R2 gives `r_0` comparable to delta and R3 is of order `T^(d+2sigma+2)`. The true source debit is of order T. Therefore merely sending T to zero does not close R16. Enlarging h shrinks the permitted ball through R11--R13, so that parameter cannot be increased for free either. A source-sensitive communicating cohort, a stronger native receiving estimate, or another relation among source, separation and reachability is still required.

The supported gain is a concrete simplification of the mathematical bottleneck: the current fixed envelope geometry permits a separate-own-row open-ball argument, and the selector-precision penalty is absent from its reachability constant. The original theorem remains unresolved.
