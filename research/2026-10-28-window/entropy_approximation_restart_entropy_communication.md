# Conditional-restart entropy excludes an immutable spatial label

Date: 2026-10-28. Author: `/root/entropy_approximation`.
Status: new actual-law communication lemma candidate; independent audit
requested. It will be used only under the explicit uniform logarithmic
square budget below. It is not asserted for the unrestricted kernel class.

Inputs: the actual-source entropy theorem EAD and its audit; the tagged
phase full-support theorem TFS and its independent audit. The proof uses
ONLY deterministic restart times, so no unproved stopping-time entropy
principle is needed.

## RCE1. Law, budget, and conclusion

Let an existing conservative kinetic semimartingale on [0,T] have X'=V,
zero symmetric-truncation velocity drift, no continuous velocity martingale,
and predictable even multiplier k_t(omega,w) between lambda and Lambda.
Let a(w) be ONE deterministic Borel even function, independent of all
base variables and history, with lambda_a<=a(w)<=Lambda_a for positive
finite constants. Suppose, almost surely for almost every physical time,

    int |k_t(w)-a(w)|^2 |w|^(-d)dw <=B<infinity.         (RCE1.1)

The baseline itself may be any deterministic stable-comparable increment
profile; it need not be constant or radial. The bound B is uniform over
physical time and paths. Stable normalizations are absorbed into constants.

If I is an initial binary label with both probabilities positive, there
CANNOT be a Borel chi(t,x) in {0,1} such that

    I=chi(t,X_t) for dt tensor P-almost every point.      (RCE1.2)

History dependence in the actual k is allowed. No common Markov kernel
or uniqueness of the original problem is assumed. No initial moment is
needed in the final statement; the proof first conditions on compact
initial events, which have the moments needed by EAD.

## RCE2. Entropy after conditioning at one deterministic time

Fix a deterministic s, a positive-probability event E in F_s, and work
under P(.|E) on the future interval. Martingale increments retain their
characteristics after this initial conditioning. In particular the same
predictable bounds and (RCE1.1) hold; conditioning is not a generator
replacement or a terminal-event tilt.

For clarity EAD extends to these predictable-history controls by its
actual weak-forward argument. At time t condition k_t(w) on the current
phase point under this future law. The remainder k_t-a is a bounded
L2(|w|^(-d)dw)-valued random variable by (RCE1.1). Its conditional
expectation gives one joint Borel averaged coefficient bar k(t,z,w).
It is even and stable-comparable, and conditional Jensen gives

    int |bar k(t,z,w)-a(w)|^2 |w|^(-d)dw<=B

for dt times phase-law-almost every (t,z). The original one-time phase
measures solve the forward equation with bar k. This does NOT assert
that the original path law has bar k as its predictable compensator.

The EAD proof only uses this forward equation, the bounded posterior
coefficient identities, and the actual stable moment bound. Its
convolution equation and entropy estimates therefore apply unchanged.
The factorized summand is b_base=1, c_base(w)=a(w), of Hilbert product
at most Lambda_a. The remainder payment is at most B times the horizon,
since min(1,|w|^sigma)|w|^(-d-sigma)<=|w|^(-d). Thus every conditional
future law with uniformly bounded initial beta moment has phase occupation
density rho and the uniform bound

    int_0^tau int rho log_+rho <=H_tau,                  (RCE2.1)

where H_tau depends only on the stable bounds, Lambda_a, B, tau, and that
initial moment bound. Every step stays on the SAME actual law.

It follows for every phase-spacetime set D and M>1 that

    E int_0^tau 1_D(t,Z_t)dt
                         <=M |D|+H_tau/log M.           (RCE2.2)

The entropy theorem's possible zero phase-density representatives do not
affect this inequality. Stopped occupation is smaller, but the argument
below does not even need to stop the law.

## RCE3. The estimate is uniform under kinetic rescaling

After a deterministic restart at s, center at (x_s,v_0) and scale r>0:

    t=s+r^sigma u,
    V'_u=(V_t-v_0)/r,
    X'_u=(X_t-x_s-(t-s)v_0)/r^(1+sigma).

Then (X')'=V', the transformed multiplier is k'_u(w)=k_t(rw), and
the baseline is a_r(w)=a(rw). Stable bounds, evenness, and zero symmetric
drift are preserved. The logarithmic measure is dilation invariant, so

    int |k'_u(w)-a_r(w)|^2 |w|^(-d)dw<=B.                (RCE3.1)

The baseline sup bound stays Lambda_a. Hence (RCE2.1)--(RCE2.2) have
one common constant on a fixed normalized horizon whenever the rescaled
initial phase lies in a fixed compact box. This holds regardless of how
small P(E) was: no division by P(E) enters the uniform row bound or the
rescaled initial compact support.

Choose once a sufficiently small structural tau>0. If the rescaled
initial |X'_0|,|V'_0| are at most 1/4, the stable maximal increment bound
gives

    P(sup_(u<=tau)|V'_u-V'_0|>1/4)<=C tau 4^sigma<=1/4.

Reduce tau further so tau<=1/2. On the complementary event, |V'_u|<=1/2
and |X'_u|<=1/4+tau/2<=1/2 for every u<=tau. Therefore for
Q=(0,tau) times B_1 times B_1,

    E int_0^tau 1_Q(u,Z'_u)du>=3tau/4.                 (RCE3.2)

Let H be the corresponding uniform entropy constant. Choose M large
enough that H/log M<tau/8 and then eta>0 so M eta<tau/8. Every set
D contained in Q with |D|<eta has occupation less than tau/4. These
choices are fixed before any density cylinder or rare initial event.

## RCE4. A tagged density cylinder and the deterministic restart

Assume (RCE1.2). For tag one choose N so the initial event
E_1={I=1, |Z_0|<=N} has positive probability. By RCE2 the conditional
phase occupation is absolutely continuous and has positive mass. It is
carried by the phase-spacetime set

    A_1={(t,x,v):chi(t,x)=1}.

Consequently A_1 has positive Lebesgue measure in some bounded interior
region with 0<t<T. Choose a kinetic Lebesgue density point
(t_0,x_0,v_0) there.

Here the differentiation basis can be justified directly: the kinetic
group law (t,x,v) circ (s,y,w)=(t+s,x+y+s v,v+w) has Lebesgue Haar
measure and homogeneous dilations (r^sigma t,r^(1+sigma)x,rv).
The maximum quasi-norm of |t|^(1/sigma), |x|^(1/(1+sigma)), and |v|
has a fixed quasi-triangle constant and doubling ball volumes. The
ordinary disjoint-ball covering proof gives its weak-(1,1) maximal
inequality; approximation of L1 functions by continuous functions then
gives differentiation almost everywhere. Backward cylinders of the
fixed shape below are contained in comparable balls and have a fixed
positive volume proportion, so the same density conclusion holds for them.

For r small put s=t_0-tau r^sigma>0 and
x_s=x_0-tau r^sigma v_0. Let

    Q_r={s<t<t_0,
         |x-x_s-(t-s)v_0|<r^(1+sigma),
         |v-v_0|<r}.                                   (RCE4.1)

It is the inverse rescaling of Q in RCE3. The density property permits
r so small that the RESCALED volume of Q_r minus A_1 is less than eta.

By tagged phase full support TFS, the event

    E={I=0, |X_s-x_s|<r^(1+sigma)/4, |V_s-v_0|<r/4}

has positive probability. TFS needs only the actual stable bounds and
conservativity, and its fixed-time statement applies at this deterministic
s>0. If desired, first restrict tag zero to a positive compact initial
subevent; TFS then gives the same positive conclusion. No uniform lower
bound on the probability of E is needed.

Condition on E and rescale as in RCE3. Its initial phase lies in the fixed
quarter box, its budget is unchanged, and its label remains zero. The
confinement estimate gives occupation at least 3tau/4 in Q. The entropy
small-set estimate gives occupation less than tau/4 in the rescaled
complement of A_1 within Q. Hence

    E_(P(.|E)) int_0^tau 1_(rescaled A_1)(u,Z'_u)du
                                                     >=tau/2>0.

This contradicts (RCE1.2), since I=0 on E. The proof is complete.

## RCE5. The removed LSP channel and the exact remaining interface

The LSP construction removes the fixed finite even density
J(w)=c(1+|w|)^(-d-sigma), with J<=lambda nu_sigma/2. If an original
limit multiplier is a0+r_t with uniform logarithmic square budget for
r_t, the residual multiplier can be written

    k_t^res(w)=[a0-J(w)/nu_sigma(w)]+r_t(w).

The bracketed baseline is deterministic, even, bounded, and at least
lambda/2. Thus RCE applies with exactly the SAME residual budget B.
One must not incorrectly charge J/nu_sigma to the GLOBAL logarithmic
square norm at infinity, where that charge need not be finite. It is
absorbed into the rank-one increment baseline instead.

This establishes communication for the actual limiting class once the
uniform row-wise global budget is present. It does not show that an
arbitrary unrestricted stable law has such a budget. For the proposed
row-wise sliding-window extension, the separate remaining interface is
a support/constraint-preserving direct realization of sharp classical
failure profiles and weak-star closure of the row-wise control sets.
The general constrained TVA Jensen step must not be assumed for a
non-product global L2 constraint; RCE does not use that step.

## RCE6. Predictable finite-Hilbert references, including a scalar baseline

The same proof works under the following slightly more general premise.
Let H be a real separable Hilbert space, let b_t be a strongly measurable
predictable H-valued process with ||b_t||<=B_H, and let c(w) be ONE
deterministic bounded strongly measurable even H-valued increment function
with ||c(w)||<=C_H. Assume

    k_t(w)=<b_t,c(w)>+r_t(w),
    int |r_t(w)|^2 |w|^(-d)dw<=B                         (RCE6.1)

pathwise for almost every time, while the FULL actual k has the original
stable bounds. Positivity of the factorized summand is unnecessary.
The conclusion excluding (RCE1.2) remains valid, with constants allowed
to depend on R_H=B_H C_H.

Here are all changed interfaces. Under any deterministic-time initial-event
conditioning, both bounds remain pointwise bounds. Conditional averaging
given current phase gives bar b(t,z)=E[b_t|Z_t=z], of norm at most B_H,
and bar r(t,z,w)=E[r_t(w)|Z_t=z], whose logarithmic L2 norm is at most
sqrt(B) by conditional Hilbert-space Jensen. The averaged kernel therefore
has the exact EAD decomposition <bar b(t,z),c(w)>+bar r. Its weak forward
equation and actual stable moments pay RCE2 without any additional
assumption on the evolution of b_t. Under kinetic rescaling c becomes
c(rw), whose H norm bound is unchanged; the global remainder budget is
again dilation invariant. Thus RCE3--RCE4 apply verbatim.

In particular take a predictable scalar A_t in [lambda,Lambda]. A row
budget int|k_t(w)-A_t|^2 dmu_log<=B uses H=R, b_t=A_t, c=1. After
LSP removes J, the baseline A_t-J(w)/nu_sigma(w) has the two-dimensional
factorization

    b_t=(A_t,1),
    c(w)=(1,-J(w)/nu_sigma(w)).                          (RCE6.2)

Its factor product is uniformly bounded because 0<=J/nu_sigma<=lambda/2.
The global residual budget is exactly unchanged. The actual residual
compensator remains between lambda/2 and Lambda, so the confinement and
TFS steps have their required stable lower bound. This supplies the
communication conclusion for the scalar-augmented row-control limit.
No assertion about preserving such a row constraint in a PRELIMIT
small-jump cutoff is made here; that separate issue is handled by
compact-annulus closure in the original-classical realization.
