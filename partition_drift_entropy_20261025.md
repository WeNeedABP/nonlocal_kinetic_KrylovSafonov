# A label-averaged drift budget without a label-count loss

Written by `/root/fresh_projected_mechanism`, 2026-10-25.

Status: author-checked auxiliary candidate. The result gives an entropy price
for an entire finite partition by future events, without stopping small
likelihoods. It is a refinement of the Doob calculation in
`conditioned_focus_entropy_20261025.md`, frozen
`4a626f8590f7b9c30db6041b2500cb0b437e9ab3`. It does not provide the missing
spatial cluster selection or projected occupation estimate.

## PDE1. Exact mixture accounting for Doob jump rates

Work in the bounded-jump martingale setting of CFE2, in d=1. Under P,
dX=Vdt, V is a square-integrable pure-jump martingale with predictable
compensator k_t(w)dw dt, and a_t=integral w^2k_t(w)dw<=a_1. Let
{E_1,...,E_N} be a terminal measurable partition, omit zero-probability
members, and put

\[
 p_i=P(E_i),\quad Q_i=P(\cdot\mid E_i),\quad
 h_i(t)=P(E_i\mid\mathcal F_t),\quad
 q_i(t,w)=h_i(t,\hbox{post }w)/h_i(t-).
\]

The ratios on h_i(t-)=0 can be assigned arbitrarily because those pre-states
have zero Q_i mass. Let b_i and a_i^Q be the Doob velocity drift and
quadratic jump rate, and let

\[
 H_i(t)=\int(\sqrt{q_i(t,w)}-1)^2k_t(w)dw.
\]

CFE gives |b_i|^2<=2(a_i^Q+a)H_i and
E_(Q_i) integral H_i<=log(1/p_i). Initial information can only reduce the
dynamic entropy budget, so no initially trivial sigma-field is required
for this upper bound.

The exact mixture identities are

\[
 \sum_i p_i\mathbb E_{Q_i}a_i^Q(t)=\mathbb E_Pa_t,
 \qquad
 \sum_i p_i\mathbb E_{Q_i}a_t=\mathbb E_Pa_t.
 \tag{PDE1.1}
\]

For the first identity, at every pre-state the Q_i density is h_i/p_i,
so the summed integrand is
sum_i h_i q_i w^2k=sum_i h_i(post)w^2k=w^2k. The second is ordinary
conditioning. This cancellation is lost if one first bounds each
q_i separately by an inverse small likelihood.

## PDE2. The summed L1 drift costs only the partition entropy

Define the Shannon entropy H(p)=sum_i p_i log(1/p_i). Cauchy--Schwarz on
the joint measure sum_i p_i Q_i, followed by CFE's pointwise inequality,
gives at almost every time

\[
 \sum_i p_i\mathbb E_{Q_i}|b_i(t)|
 \le2\sqrt{a_1}
       \left(\sum_i p_i\mathbb E_{Q_i}H_i(t)\right)^{1/2}.
\]

Integrating in time and using the summed entropy bound yields

\[
 \boxed{\quad
 \sum_i p_i\mathbb E_{Q_i}\int_0^T|b_i(t)|dt
 \le2\sqrt{a_1T H(p)}.\quad}
 \tag{PDE2.1}
\]

There is no multiplicative N, inverse p_i, or likelihood cutoff in this
inequality. A finite partition has H(p)<=log N. Only the finite-partition
statement is asserted here.

The bound controls the averaged first absolute drift moment. It does not
bound sum_i p_i E_(Q_i)b_i^2. In particular it cannot be substituted for
the within-population L2 drift term in CFE1 without an additional argument.

## PDE3. A conditioned two-copy strip budget

For each label i take two independent copies under Q_i, denoted
(X^1,V^1),(X^2,V^2). Write D=X^1-X^2 and A=V^1-V^2. Let
Theta_epsilon(D)=max(-epsilon,min(D,epsilon)); smooth approximations can
be used initially. The exact product identity is

\[
 d[\Theta_\epsilon(D)A]
 =\mathbf1_{\{|D|<\epsilon\}}A^2dt
  +\Theta_\epsilon(D)(b_i^1-b_i^2)dt+d\mathcal M_t.
\]

There is no jump remainder in A because the test is linear in A, and D is
continuous finite variation. The martingale is justified by the conditional
second moments and localization. The nonsmooth limit uses nonnegative
smooth derivatives tending to the open-strip indicator; a boundary version
can be obtained by increasing epsilon.

Take expectations, sum with weights p_i, use |Theta_epsilon|<=epsilon,
and apply PDE2.1. Since the mixture sum_i p_i Q_i equals P at each time,

\[
 \boxed{\begin{split}
 &\sum_i p_i\mathbb E_{Q_i\otimes Q_i}
   \int_0^T\mathbf1_{\{|X_t^1-X_t^2|<\epsilon\}}
                 |V_t^1-V_t^2|^2dt\\
 &\qquad\le
 2\epsilon\big(\mathbb E_P|V_0|+\mathbb E_P|V_T|\big)
       +4\epsilon\sqrt{a_1T H(p)}.
 \end{split}}
 \tag{PDE3.1}
\]

This is an exact future-label interaction estimate. It retains the drift
created by conditioning and pays its entire partition-averaged contribution
by entropy. It does not suppose the conditional laws remain martingales or
retain increment-even lower bounds.

## PDE4. The remaining selection problem

To turn PDE3.1 into a projected occupation estimate, one would need a
partition for which persistent occupation of a small spacetime set forces
many same-label close-position pairs with enough relative velocity, while
the partition entropy stays controlled at the relevant scale. Arbitrary
receiving sets need not lie in a single narrow spatial cluster, and a new
label chosen at every observation time is not covered by one terminal
partition budget. These are substantive missing steps, not consequences
of the displayed inequalities.
