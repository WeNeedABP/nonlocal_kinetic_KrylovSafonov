# Independent audit of remote gray receiving energy with small native fidelity

Date: 2026-11-17 UTC. Reviewer: /root/native_information.
Verdict: **NO_GAP_FOUND** at the stated one-color auxiliary scope.
This is a mathematical reconstruction, not formal verification or external
expert certification. The reviewer did not develop the construction.

## Frozen candidate and exact dependencies

Reviewed completely: RGT26 v1,
`../notes/challenge_remote_gray_receiver_energy_with_small_native_fidelity.md`,
Git blob **afec2527e8471fb27d532a8d132757bf1a0653e4**.

The translated finite template and the exact natural-row construction
use the same frozen LRE/LGE/NSL/NSM inputs listed in RGT. I previously
reconstructed the relevant full constructions in the separate audits:

- LGE audit **56789fc684c5265a39097ddcb2f986e71a9b5d48**;
- NSL audit **8934eb0a67331f4bf84db4bdbbde758fd9693d33**;
- NSM audit **b34a08530804c7ecf5b54bf845d2c9774e7aa162**.

This audit checks the NEW remote scaling, relative exterior margins,
complete attainable-interval argument, Lyapunov moments, unscaled
reward fidelity, and fixed-gray energy. No conclusion about a two-color
native failure sequence is inherited from those auxiliary constructions.

## 1. The natural fourth-moment estimate is valid with full tails

For W=1/g, direct substitution in the full natural generator gives

    L_q^g W=(L_q(gW)-W L_q g)/g=-V_g^q W.

The identity is legitimate at each fixed sender. On large marks,
Q(v,w)W(v+w)=q(v,w)/g(v), whose integral is finite because the
large physical Levy mass is finite. The sender term is paid by the
complete natural large-mark rate. On small marks, paired Taylor
expansion supplies the integrable quadratic remainder. Thus the
formula does not assume the desired fourth moment in advance.

NLA's full Student potential estimate bounds |V_g^q| uniformly over
the fixed original even row interval. Localizing the actual process
and using the nonnegative Lyapunov test therefore gives, by Gronwall,
a bound for the stopped expectation of W, including its exit jump.
Fatou then gives E W(V_t)<=exp(Ct)W(v). This proves the uniform
fourth-moment estimate because W is a constant multiple of
(1+|v|^2)^2. Starting with eta is allowed since int eta/g is finite.

The same bounds imply E|V_t|^2<=C(1+|v|^2) from a fixed starting
velocity. Integrating X'=V and applying Jensen yields RGT6. From
the eta start, it also yields both assertions in RGT26, including
E sup_t |X_t|^4<=C E int |V_t|^4dt. No density of the parent position
or replacement by an original-law moment is used.

## 2. The fixed baseline and its remote lower/upper values

The baseline q_0=1 is an actual natural process. Its ground formula
has bounded relative initial-velocity derivatives of every fixed
order; the bounded ground potential has the same property. The
derivatives of psi_D are uniformly bounded for D>=1. Differentiating
that exact formula therefore gives the stated uniform phase derivative
bounds for U_0^D. In particular its paired small-mark mass and complete
large-mark mass have the uniform upper bound C_0.

For RGT7, on the original additive event sup |L|<=zeta |v|,
the reward times satisfy s-t>=1/6. The starting position costs at
most (delta_x/epsilon)|v|<=|v|/24, and zeta can be fixed so that
the integrated noise costs at most another |v|/24. Hence every
reward position has magnitude at least |v|/12. The original event
has probability at least one half for |v|>=epsilon D and D large.
On this event the terminal ground ratio is bounded below uniformly
and the exponential potential factor is bounded below. Integrating
the nonnegative reward against that exact density proves a positive
lower bound c_epsilon for the SAME natural expectation. There is
no inaccurate additive comparison at a small tail value.

The sequential choices in Section 3 are feasible. First obtain c_A
at velocities of size at least A D/2 with fixed A. Choose epsilon
so that C epsilon^2 is much smaller than c_A; obtain c_epsilon;
then choose delta_x using c_epsilon and finally increase D_0.
These choices give all three listed lower/upper statements on the
entire spatial slab, with constants independent of N,D.

At velocities in B_1(A D e_1), the original event sup |L|<=D
has uniformly positive natural probability by the same exact density
argument. All reward positions on that event have norm <=C_A D,
so the payoff is uniformly below one there. This supplies a fixed
strict upper bound b_0<1 for the expectation, not merely a pathwise
bound on a reference process. The lower bound a_0 can be chosen
using c_A. A fixed sufficiently small laminate amplitude then keeps
the entire remote root in one fixed interior interval [a_g,b_g].

## 3. The two relative receiving channels pay the exterior error

For |v|>=epsilon D, retain receivers u in B_1. The sender has
baseline value at least c_epsilon and the receiver has value at most
c_epsilon/4. The first paired natural difference is therefore
negative with the declared lower magnitude. After the Levy density
is included, its coefficient is

    g(u)|v-u|^(-4)/(pi^2 g(v)),

which is uniformly comparable to g(u) for large v. The opposite
receiver 2v-u contributes only O(|v|^(-4)) in total, uniformly in
D and the baseline parameter. The triangle inequality proves RGT8.

For |v|<=epsilon D, retain u in B_1(v_D). Both u and 2v-u have
magnitude at least A D/2, while the sender's baseline value is at
most c_A/4. Both first differences have the same positive sign.
The receiving ground contributes D^(-4), and the physical mark
kernel contributes a further D^(-4). Division by the sender ground
g(v) gives exactly RGT9, c D^(-8)/g(v).

The perturbation at these low senders is zero at the sender. Its
receiving support has volume O(r^3) and amplitude O(r^2); all
nonzero receivers are in the same remote root, so they carry the
same D^(-8)/g(v) factor. This proves RGT15 with the factor r^5.
Thus the perturbation is relatively small compared with the actual
baseline margin even at compact senders, where that margin is tiny.
A uniform O(r) error alone would not have been sufficient there.

For high senders outside the root, the complete uniform natural rate
above the root collar and the O(r^2) amplitude give the coarser Cr
bound, which is sufficient against RGT8. These two regions cover
all exterior senders. Choosing the perturbation at most one fifth
of the baseline mass, for example, makes it at most one quarter
of the perturbed mass and justifies the stated relative comparison.

## 4. Translation, cutoff scale, and the all-size selector margin

Translation of the hierarchy to v_D does not change its Euclidean
cell geometry. On the fixed-size root, g(v) is comparable to g(v_D),
and every fixed relative ground derivative is uniformly bounded.
In the prefix conjugation estimate, both the supremum and the
second derivative of g times the compact prefix acquire a common
g(v_D) factor; division by the sender ground cancels it. The future
collar and amplitude tail estimates are likewise unchanged. This
reconstructs the uniform RGT14 bounds from the exact NSL proof.

The spatial cutoff scale delta_x D is necessary and sufficient.
On the velocity support, |v|=O(D), while |grad_x theta_D|=O(D^(-1)).
Thus (partial_t+v dot grad_x)theta_D is bounded independently of D,
and multiplying by h_(N,D) gives the uniform O(r^2) transport
remainder. In RGT13 the signed baseline symbol A_0^D is read as
the full paired integral int mathscr D_(U_0^D) dnu, equivalently
2L_1^g U_0^D; this is the value fixed by baseline harmonicity.

Inside the remote root, compact receivers continue to supply a
fixed negative paired mass independently of the fine perturbation.
One can choose a_0 using c_A and r small enough that the sender
remains at least c_A/2, while a compact receiver is at most c_A/4
(and also satisfies the stronger c_epsilon bound used in the note).
The opposite receiving endpoint near 2v_D has negligible integrated
mass. This proves a uniform s_c>0 in RGT18. The needed constant
choice is already available from the preceding sequential choices;
no local two-sign Hessian of the baseline is required here.

The attainable interval RGT17 is exact: the paired increment is even,
so choosing the original even coefficient at either endpoint on the
positive and negative parts realizes both interval endpoints. The
coefficient q=1 has distance at least 3S_*/4 from either endpoint
when ell=1/4 and u>2. An error at most S_*/4 therefore leaves the
claimed positive margin in the exterior and in the p<=p_0 regime.

For p>=p_0, the inequality theta_D c^k>=p_0/r is correct, since
p=theta_D r c^k rho^k and rho^k<=1. Taking r small makes the fine
saddle dominate the uniformly bounded baseline effective Hessian.
The ground-gradient correction is at most a fixed O(r) fraction
of that dominant Hessian, uniformly at translated centers. The
same finite cones as in NSL then give both P_*,N_*>=c_1 p.

Finally RGT21 gives

    u c_1 p-ell(C_0+C_1p)-C_2
                         >=(C_0+C_1p)/4>=S_*/4

for every p>=p_0, by direct expansion and p/p_0>=1. The same
calculation works at the lower endpoint. The two regimes include
p=p_0 and cover every possible perturbation size. The constants
C_i may first be fixed for r below an initial threshold; hence
choosing p_0,u and then decreasing r introduces no circular
dependence on N,D.

## 5. The smooth full-tail selector and actual payoff identification

The relative attainable margin is equivalent to
|a A_*-I_*|<=(d-1/4)S_* with the midpoint/halfwidth notation of
Section 6. The complete positive envelope H_g has uniformly
integrable full tails. The bound

    0<=S_*-int D_* tanh(D_*/(b_D H_g)) dnu<=C b_D

is therefore global in the sender. Since S_*>=cD^(-8), a fixed
multiple b_D of D^(-8), sufficiently small, preserves the displayed
fraction of S_*. The ratio in RGT22 is then strictly below the
halfwidth d, so the selector lies in the one fixed original interval
[ell,u]. Substitution gives int q_sel D_*=I_* exactly. Both D_*
and H_g are even in the physical mark, so original increment evenness
is preserved.

At each fixed N,D the denominator has a positive lower bound over
the declared time-position box and all velocities. Paired small-mark
Taylor formulas and the full H_g domination give the individual
phase and scaled small-mark derivative bounds needed for NLA's
actual-law construction. They may deteriorate with N,D, as stated.
No uniform derivative bound is imported into the quantitative claim.

The cutoff chi_D is one on a neighborhood of the support of theta_D.
Where chi_D transitions, theta_D and its derivatives vanish, so both
q=1 and q_sel solve the same baseline equation. Convex interpolation
there is exact. Outside the box the field is the original baseline.
After the implantation slab the forcing is precisely the later
spatial reward. This proves the complete equation RGT23, with zero
remaining terminal reward, under the FINAL row q_(N,D).

The bounded actual Dynkin formula then identifies P_(N,D) as that
row's own future spatial time-average field. Its range [0,1] has
already been checked directly. The baseline has not been inserted
as a reference expectation in the final law.

Scaling the ground amplitude can reserve a common positive reset
rate: Q and eta are unchanged, while one may choose the reserved
rate a_* proportional to the corresponding normalization of g^2.
Thus this step means choosing one sufficiently small common genuine
rate, not changing Q or asserting an arbitrary reset rate.

## 6. Gray energy and the actual parent/future budgets

On every final cell with theta_D=1, the Hessian is s_N M plus a
uniformly bounded baseline remainder. NSL's reflection/seminorm
argument therefore gives the same unweighted r^6 G^N cell sum.
Both velocities in each retained pair lie in the remote root and
have g comparable to D^(-4). The identity

    eta(v)Q(v,v'-v)=q(v,v'-v)g(v)g(v')/Z

then supplies the exact D^(-8) factor in RGT25. All retained values
lie in [a_g,b_g], where Phi'=1; their transformed difference is
exactly the original difference. No chain inequality loses the
lower bound. Other pairs are nonnegative and remain included.

The fourth-moment estimate for X implies EY^2<=CD^(-4) and
EY<=CD^(-2), by psi_D<=|X|^2/D^2 and the normalized reward weight.
The genuine reset count has deterministic compensator a_*t. Its
first and second moments follow from the count martingale and its
square product rule; independence from the future reward is not
needed. Cauchy--Schwarz yields E[(1+C_T)Y]<=CD^(-2), as stated.

The exact accumulated-reward process M_t=R_t+U(t,Z_t) is the
bounded conditional martingale of Y. Its jumps are those of U.
The ordinary square identity gives work <=EY^2. For the count
product, the reset contribution is the TRUE receiving square
[R_t+U(t,X_t,v)]^2, which is nonnegative. Therefore the counted
work is at most E[C_T Y^2]<=E[C_T Y]<=CD^(-2). Conditional
compensation supplies the terminal-count variant. The Lipschitz
inequality for Phi proves its future-work upper bound without
claiming Phi(U) itself is harmonic.

The pre-reward receiving fidelity follows from the actual reset
Campbell identity with receiving U=E[Y|F_t], giving a bound by
E[C_TY]. It is not inferred by replacing the parent law or from
an auxiliary reference process.

A fixed compact contains the actual entire parent X path with
probability at least one half, uniformly in N,D, by the already
proved moment bound. For large D it lies inside the growing
theta_D=1 spatial patch. Applying the deterministic pointwise
lower bound RGT25 there and then taking expectations proves RGT30.
This use of a positive path event to lower bound an unconditional
expectation does not condition a source compensator on its future.

With D_N=D_0 G^(N/16), the receiving lower bound grows as G^(N/2)
and the fidelity/counted-work bounds decay as G^(-N/8). Every row
bound, source interval, reward gap, feature transform, and gray
interval was fixed before N. The reward has no vanishing amplitude
factor; its spatial scale D_N changes as explicitly allowed here.

## 7. Accepted scope and remaining distinctions

RGT rigorously excludes a universal payment of full fresh
Gamma Phi(U) from only these one-color data, even for a fixed
smooth transform flattened near both bits. Its large receiving
energy genuinely lies inside one fixed gray interval, under the
same actual future spatial time average and full natural law.

The offending receivers escape to |v| comparable to D_N. This
does not refute a compact-velocity version without an additional
argument. More importantly, the fine cell pairs need not cross
two separated values with a fixed positive gap. A separated-level
crossing cost remains a distinct open quantity.

The native nondegenerate TWO-color coarse face and the prescribed
failure-sequence provenance are absent. The construction also does
not defeat every positive Holder exponent for one fixed tuple.
No conclusion about falsity of the target or closure of the exact
signed native source follows from this auxiliary obstruction.
