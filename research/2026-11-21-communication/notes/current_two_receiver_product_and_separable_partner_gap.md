# JPS36 — Two true receivers, their product constraint, and the separable partner gap

21 November 2026 UTC. Author: `/root/contact_current`.
**Exact auxiliary identities and a retained chronological obligation; audit requested.**

This note keeps the common receiving velocity and both actual own
post-heights. It also distinguishes a completed PAIR height from two
completed INDIVIDUAL heights. The former permits a particularly simple
same-pair source. The latter permits a stronger minimization after the
opposite parent has been integrated out. These are different interfaces.
No current lower bound sufficient to exclude TEX's fast branch is
claimed.

## 1. Actual common receiving channel

Use two actual independent parent laws on one ordinary physical-time
slice. The original heights are H_0,H_1>=0 and S=H_0+H_1. The native
EGB36 receiving trace on the genuine common-velocity channel gives

    Y_0(u)+Y_1(u)>=L_nat(X_0-X_1)                    (J1)

for a common receiving velocity u. Y_i is the true own post-height of
parent i, including its original joint physical/height receiving law.
The two physical jumps are alternatives; no simultaneous physical jump
is introduced. A conditional product of the two receiving kernels at
the same u is only a coupling used to add two compensator integrands.

Let K_h(D,W)>0 be the same CBF kernel as PKH36, and write

    K=K_h(X_0-X_1,V_0-V_1),
    r_0=K_h(X_0-X_1,u-V_1)/K,
    r_1=K_h(X_0-X_1,V_0-u)/K,
    A_i=log r_i.                                    (J2)

Every logarithm and kernel value in this note is at the SAME physical
time and observation age. On a genuine common subkernel j rho(du),
the following pointwise inequalities may be integrated with j rho and
the actual source law. No actual full row is replaced by that channel:
one retains the full scalar minima, and restricts only their
nonnegative excesses and the specified completed-source contributions.

## 2. Exact constrained two-receiver minimum for an exponential weight

Fix e>0 and a sending PAIR height U>=S. Its true post-total heights are
u_0,u_1>=0. If U=S+eta P with P>=0 an actual pair potential, then

    u_0>=Y_0+H_1,    u_1>=H_0+Y_1,
    u_0+u_1>=M:=S+L_nat.                            (J3)

The full original exponential receiving remainder, divided by its
sending factor exp(-eU)K, is

    F_i(u_i)=exp(A_i-e(u_i-U))-1+e(u_i-U).          (J4)

Its unrestricted nonnegative-height minimum is TEX's exact scalar
minimum f_{e,U}(A_i), attained at

    u_i^*=(U+A_i/e)_+,
    q_*=u_0^*+u_1^*.                                (J5)

For a prescribed total q=u_0+u_1>=0, minimizing just the two exponential
terms gives

    Lambda(q)=
      2 exp(eU+(A_0+A_1-eq)/2),  if eq>=|A_0-A_1|,
      exp(eU)[exp(A_max-eq)+exp(A_min)], otherwise. (J6)

This follows by differentiating in u_0 on [0,q]: the unconstrained
minimum equalizes the two exponential terms, and otherwise the endpoint
assigns all q to the larger A. In particular the function

    G(q)=Lambda(q)-2+e(q-2U)                        (J7)

is convex. Its minimum is f_{e,U}(A_0)+f_{e,U}(A_1), attained at q_*.
Consequently the EXACT constrained minimum under J3 is

    inf_(u_i>=0,u_0+u_1>=M) [F_0+F_1]
      = G(max(M,q_*)).                              (J8)

Thus the two true excesses R_i=F_i-f_{e,U}(A_i) obey

    R_0+R_1 >= G(max(M,q_*))-G(q_*)>=0.             (J9)

This all-tail formula includes the zero-height boundary; no moderate
likelihood restriction is needed.

When both u_i^*>0, q_*=2U+(A_0+A_1)/e. If M>q_* the equalizing branch
of J6 remains valid for every q>=q_*: indeed eq_* exceeds
|A_0-A_1| by twice the smaller positive e u_i^*. Put

    Delta=[e(M-2U)-(A_0+A_1)]_+.

In this interior case J9 simplifies to

    R_0+R_1 >= 2[exp(-Delta/2)-1+Delta/2].          (J10)

For the actual pair potential the threshold is exactly

    e(M-2U)-(A_0+A_1)
       =e[L_nat-S-2eta P]-(A_0+A_1).               (J11)

In particular a large POSITIVE product likelihood r_0 r_1 can make
the native lower constraint inactive. A lower bound on the receiving
height sum is not automatically a lower bound on this excess. The
sending S and the actual pair potential P in J11 cannot be omitted.

## 3. Combining a true receiving-power source before minimizing

Suppose the exact source on this unthinned common channel pays

    eta e [(1+u_0)^b+(1+u_1)^b],    0<b<1,          (J12)

as PCE36 does, after normalizing by the sending exponential factor.
For x,y>=0, (1+x)^b+(1+y)^b >=(2+x+y)^b. Therefore

    R_0+R_1+eta e[(1+u_0)^b+(1+u_1)^b]
      >= inf_(q>=M) {G(q)-G(q_*)+eta e(2+q)^b}.     (J13)

This is a one-dimensional lower bound on the COMPLETE combination.
The minimizing q need not be q_* or M: the concave receiving-power
penalty changes the optimization. J13 is not asserted to be the exact
minimum, because the power sum need not attain its displayed lower
bound at the equalizer in J6.

The immediate source-only bound is eta e(2+M)^b. Any improvement using
the large independent-optimizer total q_* must still retain the actual
channel rate j. In particular a broad midpoint channel has j of order

    h^(-1)(1+|W|/h^(1/sigma))^(-sigma),             (J14)

or the corresponding full-phase-radius rate of NAI36. No factor in
J8--J13 removes that rate loss by itself.

## 4. Separable individual heights give a different, stronger minimum

Now use two INDIVIDUAL heights U_i>=0, each adapted to its own original
parent history, and the separable weight

    exp[-e(U_0+U_1)].

The own actual receiving value U_i' may depend on the physical mark and
the full own receiving record. It does not depend on which opposite
parent record is used in the product law. Independent individual
terminal potentials preserve this property. A general pair potential
P in U=S+eta P does not.

Let mu_i be the finite original parent laws, including their histories,
and put nu_i=exp(-eU_i)mu_i. For a fixed parent-0 record a, write z=z(a),

    B_0(a)=int K_h(z-z(b)) nu_1(db)>0,
    P_a(db)=K_h(z-z(b))nu_1(db)/B_0(a).             (J15)

For one actual parent-0 receiving record a' with physical phase z',
define r_b=K_h(z'-z(b))/K_h(z-z(b)), and

    rbar=int r_b P_a(db)=B_0(a')/B_0(a),
    P_a'(db)=r_b P_a(db)/rbar.                      (J16)

The notation B_0(a') changes the physical phase only; the opposite
prior is frozen. The source value U_0 does not enter B_0. Because the
actual own increment Delta U_0=U_0'-U_0 is the SAME for every b,

    int [r_b exp(-e Delta U_0)-1+e Delta U_0]P_a(db)
      = rbar exp(-e Delta U_0)-1+e Delta U_0
      >= f_{e,U_0}(log rbar).                       (J17)

This uses the own boundary U_0'>=0, not the weaker pair boundary
U_0'+U_1>=0. The analogous statement holds for parent 1. It applies
to every original receiving mark and its true post-height, so the
full physical current may be integrated in the opposite parent
BEFORE taking the scalar minimum.

For a precise all-tail comparison, define

    c_Q(A)=f_{e,U_0}(A)-A
       =0 if A>=-Q,
       =exp(A+Q)-1-(A+Q) otherwise,
    Q=eU_0.                                         (J18)

Then the exact difference between the integrated minimum J17 and the
average of the separate minima is

    f_{e,U_0}(log rbar)-int f_{e,U_0}(log r_b)dP_a
      = KL(P_a||P_a')
          +c_Q(log rbar)-int c_Q(log r_b)dP_a
      >=0.                                         (J19)

The final inequality also follows directly because
r -> inf_(y>=0)[r exp(-e(y-U_0))-1+e(y-U_0)] is concave.
J19 is read first under finite logarithmic integrability, or on finite
localized kernels. The NONNEGATIVE difference defined by the two
minimizations has its usual lower-semicontinuous extension; a difference
of two infinite signed quantities is never assigned a value.

If log r_b>=-Q for P_a-almost every b, then rbar>=exp(-Q), all correction
terms vanish, and the improvement is exactly

    KL(P_a||P_a').                                  (J20)

There is no global KL lower bound without J18's boundary corrections.
The improvement is a posterior change of the actual OPPOSITE PARENT,
not an independently added observation-noise copy. It is the partner
version of SRJ's same-receiver principle, with its own actual-carrier
and nonnegative-own-height boundary.

## 5. Individual averaged potentials preserve J17 but change the source

One possible individual construction averages the genuine pair channel
against an independent opposite original path at each physical time.
Its instantaneous own receiving subkernel is

    kbar_i(t,a_i,du)
       =int j(t,a_i,a_j)rho_(t,a_i,a_j)(du)mu_j(t,da_j). (J21)

Here mu_j is a probability law. This is a dominated actual own channel:
every pair subkernel is dominated by the same own full physical row,
and the average remains dominated. PMR's conditional future-count bound
also remains valid after conditioning on the own filtration and then
averaging an independent opposite path, provided precisely the same
legal channel and terminal interval are retained. At own stopping times
this follows by first conditioning on the full independent pair
filtration, where the uniform count bound holds.

Thus an individual PCE construction can be made for kbar_i. Its true
completed own source is of the form

    B_i(t,a_i)=int mu_j(t,da_j) j(t,a_i,a_j)
          int rho E[(1+U_i')^b|a_i,u].              (J22)

This source is independent of the CURRENT opposite record. It cannot
be replaced by the same-pair expression in PCE P13. J17 remains valid,
but the source comparison now has to relate the unweighted opposite
law in J22 to the posterior P_a of J15.

For any positive integrable channel reward F(b), the exact entropy
variational lower bound is

    int F dmu_j
       >=exp[int log F dP_a-KL(P_a||mu_j)],         (J23)

when mu_j is normalized and P_a<<mu_j. The proof is Jensen applied to
F/(dP_a/dmu_j) under P_a. Infinite/zero cases have their usual one-sided
interpretation. This displays a possible exponential rare-partner loss;
J23 is not a sufficient normalized current payment.

The quantities in J19 and J23 involve the same partner but different
posterior comparisons: J19 compares pre-mark and post-mark posteriors,
while J23 compares the pre-mark posterior to the unweighted original
law. A chronological inequality relating their accumulation must be
proved before using individual averaged potentials to remove TEX's
fast branch. Pointwise same-time geometry does not supply it.

## 6. Remaining exact obligation

There are now two concrete, lawful alternatives:

* Keep the pair completion and use J8--J13 on its true two receivers,
  including J11's sending/potential subtraction and the actual rate.
* Keep individual completions and the separable product weight, use
  J17 before the opposite-parent minimization, and prove a physical-time
  estimate that charges the posterior rarity in J23 by the actual
  partner changes in J19 or another retained source.

Neither alternative has yet produced a relative bound for TEX's
unpaid far-copy tail. All time derivatives of e, CBF boundary-copy
terms, initial/final values, true legal exits, and any potential changes
remain exactly as in the corresponding current identity. In particular
J19 is an instantaneous physical receiving improvement, not a new
conservation law for a time-varying posterior.

## Exact antecedents

* EGB36 v2, `root_quantitative_extended_native_pair_barrier.md`, supplies
  the actual common-u native trace under its NCE/EHT hypotheses.
* PKH36, `current_pair_kernel_current_and_normalized_entropy.md`,
  `93c0a807fb631a29846ca93fb214029fc513394a`, supplies the complete
  normalized pair current and its actual receiving convention.
* TEX36, `current_time_weighted_exponential_pair_current_and_tail.md`,
  `d4ab011d23a6f9fe8e8893ca6329ef7d9f4fb67c`, supplies the scalar
  exponential minimum and the fast-branch warning; independent audit
  `4d9abd6a2bd5a46d1ae739129c30742ac3329bd1`.
* PCE36, `particle_post_count_embedding_and_nonlinear_receiver_completion.md`,
  `845df07a93d80f66e8ab847cc3ed48d95fee1a1a`, supplies the actual
  completed receiving-power source. It was read completely for this note.
* SRJ36 v2, `current_same_receiver_observer_jensen_gap.md`,
  `91938dc8f0d3c5d7d19e9561bda0be3855fd001d`, supplies the antecedent
  same-receiver minimization principle. J15--J20 use an opposite
  physical parent as the integrated variable and the exponential own
  boundary, rather than SRJ's double-exponential observation mixture.
* The suggestion to average individual potentials against independent
  opposite cohorts in Section 5 was supplied by `/root`; its source
  conditioning price is retained explicitly here.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
