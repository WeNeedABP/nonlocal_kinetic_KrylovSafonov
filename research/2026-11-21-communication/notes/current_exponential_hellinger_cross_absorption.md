# HCA36 — Original-law Hellinger absorption of the live height cross

21 November 2026. Author: `/root/contact_current`, following the root's
exponential-weight proposal and diagonal-scope correction.
**Auxiliary compensated estimate; independent audit requested.**
No target resolution or favorable coefficient-current bound is claimed.

The result below pays the full original velocity/height cross without a
Doob change of law or a forward-entropy stopping construction. Its inputs
are the actual HSP height, a finite ORIGINAL height first moment, and the
bounded Brier first variations. AEL35 already supplies the exponential
calculus and HGR35 the native weighted fine-face mechanism. The new step
is a sender-weighted square-root decomposition that uses their actual
Hellinger reserve directly. The resulting age average must not be
replaced by an unproved estimate on one terminal diagonal.

## 1. Same actual law and the small exponential reserve

Work on a finite interval `[s,T]` with a genuine immutable-color HSP35 v2
cohort, of total mass m, with

    E H_s < infinity,       E[H_tau | F_eta]
                 <= H_eta + A E[tau-eta | F_eta].       (A1)

Here expectations include the cohort mass; the source term after
integration is `A m(T-s)`. The physical law retains its full predictable
even row k in `[lambda,Lambda]`, zero symmetric-truncation velocity
drift, no continuous physical velocity martingale, and `dX=V dt`.
The true joint physical/height receivers are unchanged. The all-time
finite native own-height trace is an additional premise only when the
fine-face conclusion in Section 5 is used.

For `theta>0` put

    g_t=exp(-theta H_t),       ell_t=sqrt(g_t).

At a true height jump let `a=g'/g`. The convex exponential remainder is

    D_theta(H,H')=g(a-1-log a)>=0,
    (ell'-ell)^2<=D_theta(H,H').                      (A2)

The second inequality is equivalent to
`2 exp(-theta(H'-H)/2)-2+theta(H'-H)>=0`.
The concave bounded function `1-g` and the actual optional inequality
A1 give the total positive exponential reserve bound

    R_theta([s,T])
      <= E[1-g_s]+theta A m(T-s)
      <= theta [E H_s+A m(T-s)] =:theta B_H.          (A3)

R_theta includes the actual jump remainder, continuous vertical
convexity, and the favorable singular height contribution. In particular,

    H_theta := E sum_(s<t<=T, physical jumps)
                          (ell_t-ell_(t-))^2
                    <=theta B_H.                    (A4)

One may first use AEL35's bounded coordinates `H_R=RH/(R+H)`, retain
the nonnegative remainders, and pass to H by its proved compactified
height argument. The improvement from AEL's general `1+theta AT`
bound to A3 uses the finite original first moment. BRR36 supplies such
moments for its literal receiver cohorts; no transformed-height moment
is substituted.

Equivalently the actual live weight has an expected weak decomposition

    dg = local martingale - theta A g dt + dR_theta,
                                                    (A5)

where the last term is nonnegative. At singular activity the physical
coordinate is fixed and the sign is pointwise on the admissible
state/control graph, as in AEL; no path-support assertion for that
activity is needed.

## 2. An elementary sender-energy estimate for any bounded test

Let B be any predictable frozen physical test taking values in `[0,1]`.
At a true physical mark, its change is delta B and its true live-weight
change is delta g. The identity

    delta g=2 ell delta ell+(delta ell)^2             (A6)

gives

    |delta g delta B|
       <=2 sqrt(g)|delta ell||delta B|+(delta ell)^2. (A7)

Consequently, for any nonnegative deterministic integration weight w,
on any region where the indicated quantities are finite,

    |Cross_w|<=2 sqrt(H_w E_w)+H_w,                  (A8)

where

    H_w=E integral w (delta ell)^2 k nu(dw_mark)dt,
    E_w=E integral w g (delta B)^2 k nu(dw_mark)dt.

Different notation is used for the deterministic integration weight and
the physical mark when necessary. A8 follows by Cauchy--Schwarz and
the physical compensator identity. It uses only the SENDING g in E_w.
There is no unproved exchange of `g'` for g and no ellipticity assumption
on a tilted row `k g'/g`.

This distinction matters. The more immediate estimate using
`delta g=(sqrt(g')+sqrt(g))delta sqrt(g)` produces a receiver-weighted
square. A6 avoids that extra source/receiver comparison entirely.

## 3. The exact posterior test and the remaining original-row square

Use one common positive translation observer K, such as the unrevealed
SFC copy or a WFC copy at a positive age. Its physical center increment
under mark w is the known linear shift Jw. The observer is independent
of H, and no new jump history is revealed at a mark. For the actual
weighted color populations set

    p_i(o)=E[1_(I=i) g K(o-Z)],
    p=p_0+p_1,       b=p_1/p,       e_i=b_(1-i),
    D_g=integral p b(1-b) do,
    beta_i(o)=e_i(o)^2,
    B_i(Z)=integral K(o-Z) beta_i(o)do.               (A9)

The source coordinates in A9 may be the corresponding free coordinates;
the physical shift J is then the exact free-coordinate shift. Each
nonempty color is positive after convolution. A zero color has no risk
and is omitted.

Translation of the SAME output gives

    delta_w B_i(Z)=integral K(o-Z)
                         [beta_i(o+Jw)-beta_i(o)]do.

By Jensen, `k<=Lambda`, and the elementary Brier derivative identity,

    E_w <=Lambda integral w integral p
             sum_i b_i [delta_w beta_i]^2 do nu(dw)dt
         <=4 Lambda Dcal_w,                          (A10)

where

    Dcal_w=integral w integral p(o)
                     [b(o+Jw)-b(o)]^2 do nu(dw)dt.

Combining A8--10 and Young's inequality proves, for every `eta>0`,

    |Cross_w| <= eta Dcal_w
                       +(1+4Lambda/eta)H_w.         (A11)

This is the desired compensated cross estimate. All heights in A2, A6
and Cross_w are the actual joint receiving heights. The frozen posterior
coefficient, by contrast, is the original row conditioned under g-weighted
SENDING mass. It remains in `[lambda,Lambda]` because g is nonnegative:

    k_i^g(o,w)=E[1_(I=i)g K(o-Z)k(w)]/p_i(o).

No physical law with generator `k g'/g` has been constructed.

## 4. What is paid after averaging copy ages, and what is not

Let h range independently in `(h_f,H]`, with deterministic weight
`omega(h)=h^(-beta)`, where `0<=beta<1`. The actual weight g and its
physical activity do NOT depend on h. Hence Fubini and A4 give

    H_omega <= [H^(1-beta)/(1-beta)] theta B_H.        (A12)

The same bound holds when averaging terminal anchors T_* and using
`h=T_*-t`, provided each t sees an anchor interval of length at most H:

    integral dT_* E integral_(t<T_*)
         (T_*-t)^(-beta) d[(jump ell)^2]_t
       <= [H^(1-beta)/(1-beta)] theta B_H.            (A13)

This is an independent-copy or terminal-anchor AVERAGE. It is not an
estimate for one fixed terminal time. In general A4 does not bound

    E integral_(t<T_*) (T_*-t)^(-beta)
                                           d[(jump ell)^2]_t. (A14)

A finite activity measure can concentrate arbitrarily close to T_*.
No bounded density in physical time for that measure was supplied by
HSP. A11 on a fixed diagonal therefore keeps its actual weighted
Hellinger activity H_w; it may not replace it by the right side of A12.

## 5. Full SFC current, native fine powers, and a scoped integrability gain

For the standard SFC observer choose `0<A_copy<=lambda/2`, write
`a_i=k_i^g-A_copy`, and define

    v_b=b(1-b),    a=(1-b)a_0+b a_1,    delta_k=a_1-a_0,
    S=b(o+(0,w))+b(o-(0,w))-2b(o),
    Aodd=b(o+(0,w))-b(o-(0,w)).

The complete frozen Brier current has the same CBR formula

    j_g=v_b delta_k S-a(S^2+Aodd^2)/4.               (A15)

The source-side weighting has not changed the ellipticity of a. The
actual live balance, including all physical receivers, is

    (partial_t-partial_h)D_g
       >= -T_g+Cross_g-theta A D_g+dS_theta,
    T_g=integral p integral j_g nu,
    dS_theta>=0.                                   (A16)

At a nonnegative singular input atom the last sign is interpreted using
the full finite Brier secant, as in AEL, rather than an incorrect chain
equality at the old posterior. Formula A16 is otherwise the ordinary
SFC perspective product rule. The cross in A16 has the FULL original
row k. Only the frozen passive term A15 has the subtraction A_copy.

Put

    Q_half=integral p integral
       [v_b delta_k S-a(S^2+Aodd^2)/8]_+ nu.         (A17)

After pairing orientations, the retained quarter-square gives

    -T_g >= (lambda-A_copy)Dcal/2-Q_half.            (A18)

CBR's same relative first/second score argument applies with half the
positive dissipation coefficient, and gives

    Q_half(t,h)<=C D_g(t,h)/h.                      (A19)

It is Q_half that has this bound. The entire favorable Dcal need not be
bounded by D_g/h, since true large physical marks can mix two otherwise
well-separated posterior populations. That favorable term is retained.

Assume now the actual native quantitative phase separation on the whole
declared source carrier: opposite source heights at most M have kinetic
distance at least `c exp(-C M)`. The nearest-low-height-set argument in
HGR/AEL, with the stable copy's finite sub-sigma noise moments, gives
constants `a_*>0`, `theta_*>0`, and C such that

    D_g(t,h)<=C m h^(a_* theta),
        0<theta<=theta_*, 0<h<=h_0.                 (A20)

For clarity, delete the weighted mass with `H>c_* log(1/h)`, whose mass
is at most `m h^(c_*theta)`. On the remaining sources the phase gap is
a fixed positive power of h. A low-height classification error therefore
requires a copy fluctuation beyond that gap; a fixed sub-sigma moment
bounds its probability by `C h^eta_*`. Choose c_* small enough and then
theta_* so `c_*theta<=eta_*`. This is exactly the existing HGR/AEL
classification mechanism with a stable, rather than super-Gaussian,
tail. The power is proportional to theta only for small theta; it is
not asserted to grow without bound for the stable observer.

For `0<=beta<a_*theta` one consequently has

    integral_0^h0 h^(-1-beta)D_g(t,h)dh
                  <=C m h0^(a_*theta-beta)/(a_*theta-beta). (A21)

Combining A11--12, A16--19 and the exact four-edge SFC rectangle identity,
one may absorb the live cross into, for example, one half of the retained
square in A18. The error is `C theta B_H H^(1-beta)/(1-beta)`. The fine
face `h_f^(-beta)D_g(t,h_f)` tends to zero by A20. The extra derivative
of the weight is literal:

    integral omega(partial_t-partial_h)D_g
      = all four weighted edges
                    -beta integral h^(-1-beta)D_g. (A22)

A21 pays this extra term and Q_half. Thus the favorable posterior square
and the complete signed frozen current are integrable on the age-weighted
rectangle. The same is true of the actual live cross. Every limit is first
taken on a positive age floor; the nonnegative retained square and the
finite right sides justify the subsequent floor limit.

The bound is NOT uniformly small as theta decreases. A21 has the explicit
price `1/(a_*theta-beta)`. In particular, choosing `beta=a_*theta/2`
does not turn the crude coefficient-current estimate into an O(theta)
error. The cross error is small; the remaining coefficient current is
the genuinely unresolved part.

## 6. The exact relation to the weighted-copy clock

WFC's unnormalized future copy has an amplitude/horizon convolution
order, but its physical-to-amplitude comparison costs at least
`h^(-1-beta)` rather than `h^(-1)`. A20--21 show why exponential native
weights can make this extra power integrable when beta is small compared
with theta. A11--13 additionally show that the actual height cross need
not require a forward-entropy change of law to be absorbed in an age or
anchor average.

These facts do not prove the remaining WFC physical-mark diagonal
comparison or a small bound for its coefficient selection current. The
kernel, its amplitude derivative, all current labels and all age edges
must stay on the same weighted population. A normalized WFC copy also
has its own exact extra amplitude derivative and loses the displayed
Levy-measure order; that distinction is not removed by A11.

A pointwise route cannot simply demand a coefficient proportional to
theta. For the Brier score beta_i and `a=g'/g`, the favorable jump
reserve plus cross satisfies the exact scalar bound

    D_theta beta_i+(g'-g)(beta_i'-beta_i)
       =g[beta_i'(a-1)-beta_i log a]
       >=-g[beta_i log(beta_i/beta_i')-beta_i+beta_i']. (A23)

Its posterior-score relative-entropy coefficient is one, not theta.
The integrated square-root estimate A11 uses the separately small total
reserve, which is why it gives a different, valid conclusion.

Actual source or exit measures remain additional terms. Births use their
literal receiving g; exits cost their literal removed weighted mass and
may involve a finite secant at a time atom. No source/exit debt is paid
by A11 alone. The native comparison in A20 must likewise hold on the
whole carrier being classified, or outside-carrier risks must be retained.

## Exact source versions and review scope

- HSP35 v2, `fe42198eb3ab21c7ab8715666a791b6ec58385e8`, with root
  audit `4b7feb677d0406be381122d05ae460d3480e22d3`.
- AEL35, `alternative_augmented_height_exponential_kernel_lift.md`,
  `f21ee9266971d0be5ecd529f5aae61fdd25a1d48`, read completely with its
  matching original-law audit `42f0811622f5d35818b1304e832305b324a876e9`.
- HGR35, `alternative_native_height_separation_and_recorded_exponential_tail.md`,
  `809ad71fadd6f63fecc7e025d53e942746e2c86e`, read completely with its
  envelope audit `386f921382e2c741ee3dbd3d8fa7c0cb1d1c6a56`.
- SFC, `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`; CBR,
  `5dd3b3572b229db29b7b87e036d95964a0d24507`, matching audit
  `dfe0000fe98885c0797abdfbc2c80e3301c647e2`.
- WFC, `weighted_future_stable_copy_order_and_clock_cost.md`,
  `f111f945f76aeb2f86fccf58c034070c01e531e0`, read completely for the
  exact auxiliary order/clock limitation; its unresolved comparison is
  not treated as a proved input.
- NCC31, `native_tempered_brier_cross_entropy_current.md`,
  `fe1416b5a55596e687969b27c7a6159c5e568210`, has an earlier paid
  live-weight cross on its forward-entropy/Doob-stop scope. The present
  claim uses the actual HSP square-root reserve and does not transfer
  that different law or entropy stop.
