# Close actual reset records can remain separated in total variation

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.
The target and its solution-specific spatial comparison remain unresolved.

Dependencies inspected in full:

- `geometric_shell_focus_integrability_20261025c.md`, GSF1--3, frozen
  `1e212dc58dc9425eef19c04ab04c1bd068d9f6f1`;
- `one_coordinate_geometric_steering_20261026.md`, OCG1--8, frozen
  `0d7cdbfeb77664d6d9e3ed111b870007e93ef84b`;
- `reset_translation_positive_age_obstruction_20261026.md`, PAT1--5,
  frozen `7a9fbb42678af36ea624e37cff9afbe8e5a526ff`.

The substantive distinction is between a bound on the records' action on
ALL bounded tests and a bound on their action on the PARTICULAR solution.
The former is false for the offset variant constructed here. The latter
is not tested by this counterexample.

## RSS1. High-probability, supergeometric steering variant

The following parameter change to OCG is used twice. Given any fixed
`0<epsilon_*<1/8`, the failure probability of its preliminary and final
geometric good event can be made at most epsilon_*, with structural
constants now additionally depending on epsilon_*.

Keep OCG's `e=1/1024`, `c=1/512`, `beta=1/(2sigma)`,
`r_k=r_0^((1+beta)^k)`, `e_k=c r_k^beta`, and
`G=32 sum_(k>=0) r_k`. Decrease r_0 so that the two separate OCG4 noise
failure sums are at most epsilon_*/4 each. Increase the stage rate to

    q_k=[(k+5)log2+log(1/epsilon_*)]/r_k.

Its entire missing-clock sum is at most epsilon_*/16. Finally choose
the final coefficient kappa so `exp(-kappa/4)<=epsilon_*/4`.
By a union bound the full failure probability is at most
`13epsilon_*/16<epsilon_*`. This includes failure of the final tag.
No conditioning independence is used.

The geometric contraction and stopping estimates of OCG are unchanged.
Its relative entropy remains

    H(Q_rho|P)<=C_epsilon_* [1+log(1/rho)],          (RSS1.1)

where rho is the meeting accuracy used in place of l in OCG. Indeed the
new constant `log(1/epsilon_*)` inside each q_k only adds a fixed constant
to its logarithmic rate-ratio cost; OCG6's geometric sum still applies.
The number of tags is `O(log log(1/rho))`. These are finite laws for every
rho; no process with infinitely many tags is asserted.

There is also an exact offset version. In forward convention `X_i'=V_i`,
put `Y=X_0-X_1-d` for a fixed desired offset d. Replace the receiving
center by the clipped version of

    V_1(t)-Y(t)/(t_k^end-t).

Then `Y'=V_0-V_1`, and the identical OCG5 cancellation gives

    |X_0(G)-X_1(G)-d|<=rho/4,
    |X_0(S)-X_1(S)-d|<rho

on the geometric good event, with `S in [G,G+rho/4]`. This follows simply
by substituting Y in every OCG5 identity and reversing its transport sign.
Use the final hazard `(kappa/rho)1_(|X_0-X_1-d|<=rho)` with the same fixed
receiving density H. Provided `|X_0(0)-X_1(0)-d|<=r_0/2`, all initial,
clipping, noise and entropy bounds are unchanged. The coefficient K is
still evaluated at the actual positions; no spatial shift of K is made.

## RSS2. The unchanged coordinate and its oscillatory terminal test

Let the structural G,r_0 be chosen through RSS1. Set `a=r_0/(8pi)`.
Use PAT2's full stable focusing kernel until G, with this value of G:

    K_J(t,x,v,v+w)
      =b_J((x+(G-t)v)/a,(G-t)w/a)|w|^(-1-sigma),

and the constant baseline after G. Start both original coordinates
independently with V_i(0)=0 and with X_i(0)/a in nu_J on its centered
period. Only coordinate 0 will be reset. Hence coordinate 1 retains the
exact focus-coordinate invariant law from PAT2, and in particular

    E psi_J(X_1(G))>=3b/4,
    psi_J(x)=-cos(L^J x/a).                         (RSS2.1)

Here b=b0>0 is GSF's fixed bias. The expectation uses GSF2.3 for the
individual J-th frequency, not the concentration-set probability alone.

The mixed starts are supported in `|X_i(0)|<=r_0/8`. All original kernels
have the same lambda,Lambda stable bounds and retain every original jump.
Their finite-shell construction and admissibility are as in PAT2. The
coupled control only observes coordinate 1; it does not alter its law.
For RSS2.1, continue the global original coordinate 1 beyond any common
record stop, with all added kernels disabled after that stop. This is an
auxiliary continuation only; failed records remain discarded. It makes
`X_1(G)` in RSS2.1 and RSS3 an unstopped original variable even on failed
paths. Thus no invariant-law assertion is made for the frozen stopped
coordinate. On the good event no stop occurs, so the continuation never
changes a successful geometric comparison or any displayed path bound.

## RSS3. Half-period spatial separation with arbitrarily small physical distance

Put

    d_J=pi a/L^J,   l_J=2d_J,   rho_J=theta d_J,

where theta is a small positive structural constant to be chosen. For
all sufficiently large J, RSS1's initial proximity and its small-rho
requirements hold. Use its offset-target steering with d=d_J and
rho=rho_J. Its final successful records have the same clock S and fresh
mark U, and their positions satisfy

    |X_0(S)-X_1(S)|<=d_J+rho_J<l_J                 (RSS3.1)

whenever theta<1. The final intensity is at most
`kappa/rho_J=(2kappa/theta)/l_J`, so it is still of order `1/l_J` with
only structural constants. By RSS1.1 its total path entropy is at most
`C[1+log(1/l_J)]`. Its fixed positive observation age G is independent
of J; its final window has length `rho_J/4`.

Let B_J be the event of all geometric/noise/clock successes, including
the final tag. Choose `epsilon_*=b/64` in RSS1. Then

    Q_J(B_J^c)<=b/64.                              (RSS3.2)

On B_J, all source velocities are below 3/4. Therefore

    |X_1(S)-X_1(G)|<3rho_J/16,
    |X_0(S)-X_1(S)-d_J|<rho_J.

The derivative of psi_J has supremum `L^J/a=pi/d_J`. Since
`psi_J(x+d_J)=-psi_J(x)`, these facts give

    |psi_J(X_1(S))-psi_J(X_1(G))|<=3pi theta/16,
    |psi_J(X_0(S))+psi_J(X_1(G))|<=19pi theta/16.

Consequently, on B_J,

    psi_J(X_1(S))-psi_J(X_0(S))
                  >=2 psi_J(X_1(G))-(11pi/8)theta.  (RSS3.3)

Let mu_(0,J),mu_(1,J) be the two successful finite marginals on (S,x,U).
Their masses agree and are at most one. Since the integrand below is
always bounded in absolute value by two, (RSS2.1)--(RSS3.3) yield

    integral psi_J(x) [dmu_(1,J)-dmu_(0,J)]
      =E_Q[1_success (psi_J(X_1(S))-psi_J(X_0(S)))]
      >=2 E_Q psi_J(X_1(G))-4Q_J(B_J^c)-(11pi/8)theta
      >=3b/2-b/16-(11pi/8)theta.

Take, for example, `0<theta<=b/(16pi)`. The right side exceeds b.
Thus

    ||mu_(1,J)-mu_(0,J)||_TV>=b>0,                 (RSS3.4)

although `l_J->0`, the physical clocks and receiving marks coincide,
and the actual successful positional coupling satisfies RSS3.1.

The mixed-start statement also gives deterministic-start examples if a
uniform claim is formulated only for point starts. The displayed signed
expectation is the average of the corresponding deterministic-pair
expectations under the fixed protocol. Hence at least one starting pair
in the same compact initial region has signed expectation at least b
(or arbitrarily close if a supremum is not attained). That chosen pair
inherits all pathwise support and entropy assertions of the protocol.

## RSS4. Scope and the unchanged target interface

RSS3 is a counterexample to a generic vanishing-TV comparison for
positive-age close-position reset records, even with one unchanged
coordinate, logarithmic entropy, full original stable noise, bounded
pre-stop/receiving velocities, and only `O(log log(1/l))` tags.

It uses a deterministic half-period OFFSET in the steering target.
It does not assert RSS3.4 for OCG's exact zero-offset protocol, nor for
the original fixed-count, fixed-window SRE crossing observation. Those
restrictions matter and must be retained in every summary.

Most importantly, psi_J is an arbitrary test, not the near-extremal
solution from OCG7/SRE6. A solution-specific signed comparison could hold
even though RSS3.4 holds for these tests. For example the naive bounded
candidate `(1+psi_J(x))/2`, independent of t,v, has collision term zero
but transport source `v partial_x psi_J/2`, whose supremum grows like
`L^J/a`; it does not satisfy the uniformly bounded, vanishing-source
requirements of the contradiction argument. No admissible target
counterexample follows.

## RSS5. Logarithmic-entropy sharpening of PAT's concentration obstruction

RSS1 with ZERO offset can replace the dyadic steering stages in PAT3.
Choose `epsilon_*<=kappa_0/8`, use its fixed G for the same focus kernel,
and keep PAT's final strip width

    l_J<=min(r_0/256, a b/(16D_J)).

Because coordinate 1 remains unchanged, PAT2.2 still gives focus-event
probability at least kappa_0. On the high-probability good event, its
post-G displacement and the recorded pair separation are both O(l_J),
so PAT4's same Lipschitz estimate forces both record positions into F_J.
The union bound now leaves mass at least `kappa_0-epsilon_*>=7kappa_0/8`
there, while `|F_J|<=C_a exp(-cJ)->0`.

Thus PAT's failure of a uniform INDIVIDUAL spatial translation modulus
also holds for the zero-offset OCG protocol with total entropy
`O(log(1/l))` and `O(log log(1/l))` resets. This refinement still does not
prove failure of the DIFFERENCE comparison for zero-offset records;
two equally rough measures can coincide exactly.
