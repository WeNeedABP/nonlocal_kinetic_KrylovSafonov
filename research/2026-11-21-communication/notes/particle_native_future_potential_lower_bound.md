# NFL36 — Actual future geometry gives a lower bound on the pair potential

21 November 2026 UTC. Author: `/root/height_particles`.
**Conditional native actual-law theorem; independent audit requested.**

The PMR power potential is bounded below by a function of the CURRENT
relative phase. This uses the actual future on the same terminal strip,
upper stable increment control, and the native source floor. It is not a
new potential started at each scale. For TEX's time-varying exponential,
the resulting fine upper bound has a negative correction at the same
power as its absolute copy tail. The scalar fast branch is still not
excluded, and no relative-tail estimate is claimed.

## 1. Exact setting and the legal-carrier qualification

Use the actual independent pair and notation of PMR36. Put

    D=X_0-X_1,   W=V_0-V_1,   S=H_0+H_1,
    h=T-t,       tau=log(1/h),
    R=|D_t|/h^(1+1/sigma)+|W_t|/h^(1/sigma).

The full relative physical row is even and lies between 2lambda and
2Lambda. Its compensated small jumps have no additional drift or
continuous martingale part. Retain EGB36's actual native inequalities

    S_s >=[-2 c_bar-log(|W_s|+|D_s|^(1/(1+sigma)))]_+,
    Y_0+Y_1 >=[-2 c_bar-log(|D_s|)/(1+sigma)]_+.
                                                               (N1)

Fix 0<a<1. Let P be either the uncompleted PMR/DSP power potential or
the completed NGP potential, in both cases on ONE fixed interval with
ONE fixed terminal T. Its true nonnegative compensator B satisfies

    P_t=E_t int_t^T B_s ds,
    B_s>=Gamma_s j_s a(1+S_s)^(a-1)[S_s+L_native(D_s)],
    j_s=c[(T-s)^(1/sigma)+|W_s|]^(-sigma).             (N2)

For NGP, B is the completed receiving compensator; its lower bound in
N2 uses original S and is unchanged. The gate is

    Gamma_s=chi_s 1_(|D_s|<=(T-s)^kappa),   0<kappa<1.

First prove the theorem when chi=1 throughout the comparison strip and
the expanded midpoint receiving balls are legal there. Section 4 gives
the exact stopped version. A compact legal carrier may not silently be
substituted for this global hypothesis.

All bounds below hold conditionally at an honest stopping start t, with
h=T-t and the displayed current variables known at that start. The
conditional statements are first localized on finite original states.

## 2. A uniform short-time relative-velocity event

For every r>0 and ell>0 the original relative row gives

    P_t(sup_(t<=s<=t+ell)|W_s-W_t|>r)
                       <=C Lambda ell r^(-sigma).   (N3)

Here and below the event is restricted to an available physical strip.
To prove N3, separate jumps of size greater than r/2; their compensator
has total mass at most C Lambda ell r^(-sigma). Before such a jump, the
remaining compensated martingale has expected quadratic variation at
most C Lambda ell r^(2-sigma). Its L2 maximal inequality gives the same
bound for an excursion of size r. The annular compensation has zero
drift by increment evenness. This argument uses no velocity moment and
works for every 0<sigma<2. Localize first if the martingale is initially
only local, then remove the stop by the displayed uniform bounds.

Choose a structural epsilon in (0,1/4) so that N3 with

    ell=epsilon h,      r=h^(1/sigma)(1+R)

has failure probability at most 1/2. On the resulting event E_t,
simultaneously for t<=s<=t+epsilon h,

    |W_s|<=C h^(1/sigma)(1+R),
    |D_s|<=C h^(1+1/sigma)(1+R),
    (1-epsilon)h<=T-s<=h,
    j_s>=c_1 h^(-1)(1+R)^(-sigma).                  (N4)

The position bound is the exact kinetic integral D_s=D_t+int_t^s W_u du.
The same bounds hold for predictable left limits at almost every time,
as required by the source compensator. N3 implies P_t(E_t)>=1/2.

## 3. The native lower potential

For a sufficiently large structural constant C_1 put

    theta(t,R)=tau/sigma-log(1+R)-C_1.               (N5)

Assume theta>=1 and h is sufficiently small, with threshold depending
also on kappa. On E_t, N1/N4 imply S_s>=theta and
L_native(D_s)>=1. Moreover theta>=1 implies
1+R<=C h^(-1/sigma), so N4 gives |D_s|<=C h. Since kappa<1, for all
sufficiently small h this is at most [(1-epsilon)h]^kappa. Thus the
spatial source gate is active along the entire short event, even when
R is much larger than one. In the global legal scope chi=1 there too.

The actual source then obeys, on that same event,

    B_s>=c_2 h^(-1)(1+R)^(-sigma)(1+theta)^a.

Integrating over the short interval and taking the actual conditional
expectation gives

    P_t>=c_3 (1+theta(t,R))^a/(1+R)^sigma,
                       theta(t,R)>=1.               (N6)

No upper bound on S_s is used: once L_native>=1, the unchanged-parent
term in PMR makes the lower source a j(1+S_s)^a, increasing in S_s.
Thus high actual heights cannot invalidate this lower estimate.

For U=S+eta P, where eta is the fixed coefficient belonging to the same
actual potential construction, N6 and the sending native barrier give

    U_t >=tau/sigma-log(1+R)-C_2
                +c_3 eta (1+theta(t,R))^a/(1+R)^sigma
                                     when theta>=1.  (N7)

N6 applies to completed and uncompleted potentials alike. It does not
replace any of their true receiving values by this deterministic lower
bound when a later exact current is computed.

## 4. The precise stopped or legally restricted version

Let zeta be the first exit from a region on which the expanded midpoint
receivers and N1 are legal, and use the source killed or gated there as
in its original definition. The argument proves instead

    P_t>=c_4 (1+theta)^a/(1+R)^sigma
                      P_t(E_t and zeta>t+epsilon h). (N8)

The constant c_4 includes epsilon but no conditional survival probability.
Since P_t(E_t)>=1/2, a convenient weaker form replaces the final factor
by [1/2-P_t(zeta<=t+epsilon h)]_+. This is an actual exit deficit, not a
free survival claim. If zeta itself carries a boundary payment or a
terminal jump in another construction, that original term remains.

## 5. A super-fine correction for the same weighted pair kernel

Suppose the global scope of N6 holds and use PKH's hard-cap normalized
density p with p(z)<=C exp[-c |z|log(2+|z|)]. Equivalent choices of the
Euclidean and sum norms only change constants in what follows. Fix

    p0>0,     p0 sigma<a,    q=(p0+a)/(1+sigma)>p0,
    e(h)=tau^p0,
    D_weighted=E[exp(-e(h)U_t)p(Z_h)/C_*].            (N9)

On R<=exp[tau/(2sigma)] and for sufficiently large tau, theta>=c tau.
Then N7 and the hard-cap density upper bound give

    exp(-e U_t)p(Z_h)/C_*
      <=C exp[-tau^(p0+1)/sigma+C tau^p0
          +tau^p0 log(1+R)
          -c eta tau^(p0+a)/(1+R)^sigma
          -c R log(2+R)].                            (N10)

For every fixed eta>0, minimizing the two last positive costs shows

    c eta tau^(p0+a)/(1+R)^sigma+c R log(2+R)
      >=c_eta tau^q(log tau)^(sigma/(1+sigma))         (N11)

uniformly over R>=0, for large tau. For completeness set
R_*=[tau^(p0+a)/log tau]^(1/(1+sigma)). If R<=R_* the first term
has the claimed order, with an eta-dependent constant; if R>=R_*, the
second term does. To retain half of the second term after absorbing
the positive tau^p0 log(1+R), use the same split with fixed eta-dependent
constants: around or below R_* that positive term is
O(tau^p0 log tau)=o(tau^q(log tau)^(sigma/(1+sigma))); above a fixed
multiple of R_*, it is absorbed directly by R log(2+R). This proves

    exp(-e U_t)p(Z_h)/C_*
      <=C exp[-tau^(p0+1)/sigma
                      -c_eta tau^q(log tau)^(sigma/(1+sigma))].
                                                               (N12)

On the remaining R>exp[tau/(2sigma)], simply use exp(-eU)<=1 and the
hard-cap density tail; its double-exponential decrease is smaller than
the right side of N12. Consequently, for a pair law of mass M,

    D_weighted(t)<=C M exp[-tau^(p0+1)/sigma
                      -c_eta tau^q(log tau)^(sigma/(1+sigma))].
                                                               (N13)

The threshold and c_eta may depend on the fixed eta. This is a finer
upper face for the SAME U and same actual law. It uses the future source
chronology in addition to the static native barrier.

## 6. Exact remaining limitation

TEX's unweighted absolute copy-tail bound has the same subleading power
q and logarithmic factor as N13, with constants obtained from a different
pointwise comparison. Neither estimate is a positive lower bound for
D_weighted, and neither justifies dividing an absolute tail by it.
For example M exp[-2 tau^(p0+1)/sigma] still satisfies both the sharper
fine upper face and TEX's scalar differential inequality at large tau.
No such scalar function is asserted to arise from a native actual law.

The unresolved obligation remains a same-law relative tail estimate, a
coarse value exceeding the entire paid tail with the SAME eta/potential,
or an additional actual receiving/current mechanism excluding that
branch. N6 alone is not that mechanism.

## Exact sources and provenance

* PMR36, `particle_pair_height_midpoint_receiver_source.md`,
  `696e3cf6b250f9253415e7c236845b269fcbb450`.
* DSP36, `particle_diagonal_clock_sublinear_height_potential.md`,
  `297d6fd67064cc6734f4d5273e20cdb1598a88f1`.
* NGP36, `particle_native_gated_power_receiver_completion.md`,
  `f4ca351eff04e3d9ca67568e0ff95bce361fd708`; independent direct audit
  `f80aecae127fb4fc480adfcef407afd2f3f76046`.
* EGB36 v2, `root_quantitative_extended_native_pair_barrier.md`,
  `b8703617035141d548d25fde30cd7080bec2f708`; our independent audit
  `01be26a59271416528884441eb9237e9f55a4e75`.
* PKH36, `current_pair_kernel_current_and_normalized_entropy.md`,
  `93c0a807fb631a29846ca93fb214029fc513394a`.
* TEX36, `current_time_weighted_exponential_pair_current_and_tail.md`,
  `d4ab011d23a6f9fe8e8893ca6329ef7d9f4fb67c`; its exact source and
  scalar limitation were read. TEX has a separate audit request.

The short-time maximal estimate is proved explicitly above. This note
introduces no external theorem or new stochastic law.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
