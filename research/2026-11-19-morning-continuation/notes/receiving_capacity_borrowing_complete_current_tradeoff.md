# Borrowing actual source capacity in the complete causal current

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **BCT32**, version 1.
Status: proved full-mark tradeoff and a scoped limitation of its use.
Independent audit requested. The native time/age-correlated source gate
and the unrestricted target remain open.

This is a new use of the actual unweighted ZDH convex capacity. It
combines that capacity with the entire product current before any
receiver minimization. It does not add a second copy of a reserve
already retained in that current.

Sources read completely at this use point:

- STC32, `alternative_soft_tempered_causal_log_kernel.md`,
  `b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce`;
- ZDH32, `native_zero_birth_drift_preserving_exponential_history.md`,
  `5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78`, with independent audit
  `f0bdedf6d0fd5249df991880470d19b92fd414cc`;
- EJC32, `receiving_endogenous_joint_current_fixed_clock_calibration.md`,
  `42d141f9289e5ee63cecdf15dc866ca875d9f8b9`, with independent audit
  `23cc8a76ddc5190b9ed36d39ba6a764b7a3f9b86`.

## 1. Actual quantities and the tradeoff statement

Fix one STC observer with soft exponent
`0<a<min(1,sigma)`, radial scale c, amplitude b, and m>=0. Its endpoint
multiplier is

    b_h(w)=b exp[-(|w|/(c h^(1/sigma)))^a].

Let the ORIGINAL actual physical row q(z,w) be even and satisfy
`ell<=q<=U`, with fixed positive constants. For convenience take
`b<=ell`; allowing any fixed b only changes constants below. The
row is the same one used for the source and every physical receiver.
It may be the actual ZDH feedback row already fixed over all ages.

For one finite population mu and positive features `0<g_i<=1`, put

    P_i=K_h*(g_i mu), P=P_0+P_1,
    u=P_1/P, beta_0=u^2, beta_1=(1-u)^2,
    A_i(z)=int K_h(y-z) beta_i(y)dy,
    E=int P_0P_1/P=int mu(dz) sum_i g_i(z)A_i(z).       (BCT1)

Use the TRUE optimizer and the SAME original receiver for every
output. If output padding is present, use its actual beta_i; the
real first-variation mass on the last right side is then at most the
total padded risk. Every lower bound below remains valid with that
larger risk in the negative clock term.

With padding, E_b in BCT3 and the EXACT identity BCT5 means the
REAL-source endpoint `int mu sum_i g_i L_(b_h)A_i`, computed with
that actual padded decision. The total padded functional has its
additional padding/reference endpoint and current. Those remain in
the previously declared padding current/debts, or may be included
by representing the padding as its own actual source. They are not
erased by replacing the real first-variation mass by the larger
padded risk in a negative clock. The unpadded formulas need no
such distinction.

Write `s_i(z,w)=g_i(z+D0w)/g_i(z)` and

    G=int mu(dz) sum_i g_i(z) int q(z,w)Phi(s_i)nu(dw),
    Phi(s)=s-1-log s.                                  (BCT2)

This is the UNWEIGHTED actual receiving capacity appearing in ZDH8--10.
Let Res_q be the actual-row product reserve in ZDH12, E_b the true
endpoint decision regret, and D_(M_h)E the true own-amplitude
dissipation. For every sufficiently small fixed epsilon>0,

    Res_q+(m/h)D_(M_h)E-E_b
          >=-epsilon G-C(epsilon) E/h.                 (BCT3)

All marks are included. Constants depend only on the fixed observer
and row bounds, not on the population, optimizer, feature parameter,
or native alpha. One available explicit order is

    C(epsilon)<=C[1+
       {epsilon log(1+1/epsilon)}^(-p)], p=C_1-1>0,     (BCT4)

where C_1>1 is any chosen STC constant in the normalized vertical
translation bound `|log K(z+D0e)-log K(z)|<=C_0+C_1|e|^a`.
It can harmlessly be increased to exceed one. This is not claimed
optimal. Section 5 proves that a merely logarithmic C(epsilon) is
impossible for a generic static estimate of this kind, even for ONE
linked exponential field and ONE population.

## 2. Exact scalar minimization, with the source reserve used once

At one source and one mark, suppress the index i and write

    A=A_i(z), B=A_i(z+D0w), s=g_i'/g_i,
    t_w=b_h(w)/q(z,w).

Let L denote the exact product-current logarithmic kernel term,

    L=int mu sum_i g_i int q int beta_i K_h
                         log[K_h'/K_h]dy nu(dw).

In its paired convention `|L|<=gamma E/h` by STC18. Direct expansion
of Phi, BEFORE any estimate, gives

    Res_q+L-E_b
      =int mu sum_i g_i int q
          [sB-A-A log s-t_w(B-A)]nu(dw).               (BCT5)

Here `E_b=int mu sum_i g_i L_(b_h)A_i`. Every first difference in
BCT5 is understood by symmetric annular truncation; its paired
form has the full small-mark cancellation. There is no independent
choice of s for different outputs in this identity.

Add epsilon times BCT2 to the LEFT of BCT5. The exact integrand is

    (B+epsilon)s-(A+epsilon)log s-A-epsilon-t_w(B-A).

Its infimum over all s>0 is attained at
`s=(A+epsilon)/(B+epsilon)` and equals

    F_epsilon(A,B;t_w)
       =(A+epsilon)log[(B+epsilon)/(A+epsilon)]
                                  -t_w(B-A).          (BCT6)

Thus replacing the ACTUAL common receiver by this infimum gives a
valid lower bound. It is only an inequality; no new feature, law,
output-dependent receiver, or horizon-dependent control is constructed.
In particular

    Res_q+L-E_b+epsilon G
      >=int mu sum_i g_i int q F_epsilon(A_i,A_i';t_w)nu. (BCT7)

This is why the original capacity has not been counted twice. The
whole product reserve and the borrowed epsilon G are minimized
together. No positive copy of G is retained afterwards.

## 3. Small marks have a uniform clock, with no inverse-epsilon loss

Set `rho_h=c h^(1/sigma)` and `r=|w|/rho_h`. Relative derivatives of
the actual kernel pass through the nonnegative beta_i convolution:
in normalized vertical coordinates

    |D A_i|<=C A_i, |D^2 A_i|<=C A_i,
    |log(A_i(z+D0e)/A_i(z))|<=C_0+C_1|e|^a.           (BCT8)

For r<=1, writing B_+=A(z+D0w), B_-=A(z-D0w), this gives

    cA<=B_+,B_-<=CA,
    |B_+-A|+|B_--A|<=CA r,
    |B_++B_--2A|<=CA r^2.

Taylor expansion of BCT6 in B at A has linear coefficient `1-t_w`
and second derivative `-(A+epsilon)/(B+epsilon)^2`. On these segments
its magnitude is at most `C/(A+epsilon)`. Since q and t_w are even,
the two linear terms combine into the genuine paired difference of A.
The two quadratic errors are bounded by
`C A^2 r^2/(A+epsilon)<=C A r^2`. Consequently

    F_epsilon(A,B_+;t_w)+F_epsilon(A,B_-;t_w)
                                              >=-C A r^2. (BCT9)

The constant is independent of epsilon. The physical even row q
can be kept in this paired calculation. The normalized stable integral
of r^2 on r<=1 is finite because sigma<2. Thus small marks cost
at most `C E/h`. A generic first-difference Young estimate would
lose an inverse epsilon here; it is unnecessary for this exact
output-integrated current.

## 4. The middle and far marks, with an explicit tradeoff

Put

    eta_epsilon=epsilon log(1+1/epsilon), kappa_0=b/ell.

Take epsilon small enough that eta_epsilon<kappa_0 exp(-1), and set

    R_epsilon^a=log(kappa_0/eta_epsilon)>1.             (BCT10)

For r>=R_epsilon, `t_w<=kappa_0 exp(-r^a)<=eta_epsilon`.
For every A,B in [0,1] and 0<=t<=eta_epsilon,

    F_epsilon(A,B;t)
                      >=-A[1+log(1+1/epsilon)].        (BCT11)

Here is a direct proof retaining both endpoints. As a function of
B, F_epsilon is concave, so its minimum on [0,1] is at zero or one.
At B=0 use `epsilon log(1+A/epsilon)<=A` to get the displayed
lower bound. At B=1 the expression is concave in A, is zero at A=1,
and at A=0 equals `eta_epsilon-t>=0`. It is therefore nonnegative
for every A in [0,1]. This proves BCT11 without a prior-density ratio.

The far-mark clock is at most a constant times

    [1+log(1+1/epsilon)] R_epsilon^(-sigma) E/h,

which is uniformly bounded for small epsilon, because a<sigma.

For the middle band 1<r<R_epsilon, BCT6 is monotone nondecreasing
in epsilon. Indeed, with v=(B+epsilon)/(A+epsilon), its epsilon
derivative is `log v+1/v-1>=0`. Thus

    F_epsilon(A,B;t)>=A log(B/A)-t(B-A).

Using BCT8 and `t_w<=kappa_0 exp(-r^a)` gives the pointwise bound

    F_epsilon(A,B;t_w)
       >=-C A[1+r^a+exp((C_1-1)r^a)].                (BCT12)

The first two terms have a finite full outer stable integral because
a<sigma. The remaining middle integral is at most
`C exp[(C_1-1)R_epsilon^a]`, which is bounded by the power in BCT4.
Restoring physical scale contributes exactly `c^(-sigma)/h`.

Combining BCT9--12 proves

    Res_q+L-E_b>=-epsilon G-C_*(epsilon)E/h.           (BCT13)

Use the full paired bound for L and add the nonnegative own-amplitude
term to obtain BCT3--4. Alternatively use BCT13 directly in the exact
current BEFORE the logarithmic kernel term has been separately priced;
that avoids paying its clock twice.

The proof first applies on symmetric finite annuli. BCT9 supplies
an integrable lower bound at zero, BCT11--12 supply an integrable
outer bound, and the STC paired logarithmic term is absolutely
integrable. In the native fixed-stage setting the positive source
and product reserves have their usual finite localized integrals;
otherwise retain them by Fatou as nonnegative extended quantities.
These bounds justify the full-mark limit on every strip where the
actual source capacity is finite. No inner or outer truncation error
is assigned to the native limit.

## 5. A superlogarithmic lower bound on any generic tradeoff

The lower-bound example uses EXACTLY EJC32's one fixed STC kernel,
one fixed m>0, one common probability population, and one globally
smooth bounded field W with the linked features
`g_0=exp(-kappa W)`, `g_1=exp[-kappa(1-W)]`.
Its true Brier optimizer and all original receiving fibers remain.
Write R for EJC's countersequence and

    e_R=(1+R)^(-2-sigma)exp(-R^a).

EJC proves for one fixed observer along R_n=2^(2n),

    E_R comparable to e_R,
    E_b>=c R e_R,
    m D_M E_R<=C sqrt(R)e_R,
    Res_1+Gain<=C E_R.                               (BCT14)

For any even actual row q in its fixed interval [1/2,3/2],
nonnegativity of the product Phi gives `Res_q<= (3/2)Res_1`.
Thus even the ACTUAL-row organization in BCT3 has complete deficit
at most `-c R e_R` for all sufficiently large R. The same conclusion
holds for EJC's original-row organization including its FULL best gain.

Its UNWEIGHTED actual capacity has the additional uniform bound

    G_R<=C.                                          (BCT15)

To check it, use EJC's even receiving log contrast Y_j on each source
fiber. The own source feature is one and its receiving ratio is
exp(-Y_j), so `Phi(exp(-Y_j))<=Y_j`; EJC18 proves
`int Y_j nu<=C` over all marks. The opposite source feature is delta
and its ratio is exp(Y_j). Near zero Y_j<=C|w|^2, so its Phi is
quadratically integrable. Outside the unit mark ball,
`delta Phi(exp(Y_j))<=delta exp(Y_j)<=delta/a_j`.
EJC26 makes the weighted sum of these latter costs at most e_R.
Multiplication by any q<=3/2 preserves the uniform bound. This
calculation includes the actual opposite feature and the entire tail.

Apply any claimed universal inequality BCT3 to these data with

    epsilon_n=exp(-2R_n^a).

Since `epsilon_n/e_R ->0`, BCT14--15 force

    C(epsilon_n)>=c R_n
                  >=c'[log(1/epsilon_n)]^(1/a).       (BCT16)

In particular neither a bounded C nor `C=O(log(1/epsilon))` is
possible, because a<1. The same conclusion remains true if one adds
the full best gain on the left, using BCT14's original-row version.
Kinetic rescaling to EJC's compact physical input family multiplies
G and every current term by h^(-1), leaving the dimensionless
tradeoff unchanged.

This is a GENERIC static lower bound. EJC does not have the native
original source/history or unit sharp modulus; BCT16 does not rule
out a better estimate restricted to those histories. Conversely the
upper bound BCT3 is valid on those actual histories and needs no
replacement of their row or occupation.

## 6. What total capacity alone can and cannot pay

Insert BCT13 into the exact actual ZDH current. With its physical
source clock c=A theta after the ordered classical limit, this gives

    (partial_t-partial_h)E
        >=-[c+Gamma(epsilon)/h]E-epsilon G
                                             -actual exit/padding debts. (BCT17)

Here Gamma has the upper bound just proved; for any GENERIC static
version its smallest admissible order also has BCT16's lower bound.
The native source capacity controls the unweighted ordinary-time
integral of G. It does not control its distribution over the decreasing
observation age h=T-t.

If one uses ONLY that total capacity by replacing its weight with
the worst integrating-factor weight, constant epsilon produces the
factor `epsilon (T/h_f)^Gamma(epsilon)`. Writing
`u=log(1/epsilon)`, its logarithm is bounded below, for small epsilon,
by

    -u+c u^(1/a) log(T/h_f).                         (BCT18)

Thus sending epsilon to zero does not uniformly improve that payment
on a long logarithmic age interval. The positive physical factor
exp(c t) only strengthens this particular obstruction.

Allowing epsilon to vary with age does not automatically repair this
WORST-WEIGHT use. Suppose one requires, for every h in [h_f,T],

    epsilon(h) exp[int_h^T Gamma(epsilon(r)) dr/r]
                                                      <=exp(-L), (BCT19)

with L large enough that all epsilon(h) are in the small range of
BCT16. Put s=log(T/h), u(s)=log(1/epsilon(Te^(-s))), and p0=1/a>1.
Then necessarily

    u(s)>=L+c int_0^s u(r)^p0 dr.

The absolutely continuous integral on the right obeys the scalar
Bihari differential inequality. It cannot stay finite past

    s=L^(1-p0)/[c(p0-1)].                             (BCT20)

For BCT16, which is initially stated along a sequence, the same
lower bound for the minimal tradeoff at every sufficiently small
epsilon follows by monotonicity and `R_(n+1)=4R_n`; the logarithmic
scales have a fixed ratio. This justifies its use in BCT18--20.

BCT18--20 diagnose ONLY the strategy of using a generic static
tradeoff plus the total unweighted capacity and a supremum of its
weight. They do not preclude an estimate exploiting where the actual
source work occurs in time, its correlation with posterior loss or
observation age, a better bound specific to native sharp histories,
or an additional signed original-row reserve. Those remain genuine
new obligations. No native closure follows merely by adding epsilon
times a previously bounded source capacity to the current.
