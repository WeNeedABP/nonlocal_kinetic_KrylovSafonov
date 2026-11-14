# Student velocity regularization preserves native curvature

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **VSR**, version 1.
Status: positive auxiliary theorem; independent audit requested.
No transport derivative or new-law work transfer is asserted.

## 1. A genuine smooth SAME-field regularization

Use VSC's explicit Student convolution P_l, the original native Student
ground g, and a bounded 0<=F<=1 with finite centered curvature A_gF
at the sender under consideration. For 0<l<=L define

    g_l=P_l g,
    F_l=P_l(gF)/g_l.                                      (VSR1)

Then 0<=F_l<=1. The weight g_l is uniformly comparable to g, with
constants depending on fixed L. VSC proves the upper comparison.
For the lower one, restrict the receiver to a fixed bounded y ball
carrying a uniformly positive fraction of r_l for 0<l<=L; the ratio
g(v+y)/g(v) is uniformly bounded below there.

Also every fixed relative derivative of g_l is structurally bounded
uniformly in l: differentiate g inside its positive convolution and
use |D^k g|<=C_k g. The full frozen-row potential consequently satisfies

    sup_(even |b|<=1) |L_b g_l(v)|/g_l(v)<=C_L.             (VSR2)

For small marks this follows from paired relative second derivatives;
for large marks use g_l comparable to g and the original complete
Student incoming-tail bound. Signed even b are permitted here.

## 2. Full centered curvature does not increase by a scale factor

There is a structural C_L, independent of l and F, such that

    A_(g_l) F_l(v)<=C_L A_g F(v).                         (VSR3)

To prove this, freeze any signed even |b(w)|<=1 and compute exactly

    L_b^(g_l) F_l
      =[L_b P_l(gF)-F_l L_b g_l]/g_l
      =(g/g_l) C_l^b F +(F-F_l)(L_b g_l/g_l),              (VSR4)

where C_l^b F is VSC5. VSC's kernel proof uses only |b|<=1 and
evenness, so it applies to signed b. Thus

    |C_l^b F|<=C A_gF,
    |F-F_l|<=C l^sigma(g/g_l)A_gF.                        (VSR5)

Insert VSR2 and the weight comparability in VSR4. Its absolute value
is at most C_L A_gF, uniformly over b and l<=L. Finally use the exact
even-control duality

    A_(g_l)F_l=2 sup_(even |b|<=1) L_b^(g_l)F_l.           (VSR6)

The supremum is attained measurably by the sign of the centered
increment. All integrals are legal: F_l is smooth in velocity at
fixed l, its derivatives are bounded, and the complete g_l natural
large rate is bounded by VSR2's incoming-tail calculation.

VSR3 retains the correct new centered ground g_l. Replacing it by
g inside D_g without computing that change is not part of this claim.

## 3. Strong pointwise velocity score bounds

For every fixed integer k>=1, the explicit Student kernel satisfies

    |D^k r_l(y)|<=C_k l^(-k)r_l(y).

Apply this to the positive numerators P_l(gF) and P_l(g(1-F)) and
to their common denominator g_l. The quotient rule, inductively in k,
gives

    |D_v^k F_l(v)|
       <=C_k l^(-k) min(F_l(v),1-F_l(v)).                 (VSR7)

For clarity, the estimate by C_k l^(-k)F_l follows because every
numerator derivative is bounded by C_k l^(-k) times that numerator,
and every denominator derivative has the corresponding relative
bound. Apply the same argument to 1-F_l for the other estimate.
No derivative of the original F is assumed.

This is stronger near a binary value than an unweighted C^k bound.
In particular, for either i in {0,1},

    |D_v^k F_l(v)|<=C_k l^(-k)|F_l(v)-i|.                 (VSR8)

## 4. Native consequences on the original population

Use the same prereward NGB field F and original common population M_t
as in VSC12. Binary affinity and VSC10 show

    int E_(M_t) g_l(V)|F_l(t,X,V)-I|dt <=C_L d_j.          (VSR9)

Indeed the left integrand equals
P_l[g|F(t,X,.)-I|](V), not merely an upper bound for it.
Combining VSR3, weight comparability and the paid original A_gF gives

    int E_(M_t) g_l(V) A_(g_l)F_l(t,X,V)dt<=C_L d_j.      (VSR10)

For each FIXED positive l and each fixed k, VSR8 yields the linear
velocity derivative estimate

    int E_(M_t) g_l(V)|D_v^k F_l(t,X,V)|dt
                                      <=C_(k,L)l^(-k)d_j. (VSR11)

Thus a fixed Student velocity regularization simultaneously preserves
the SAME native tag fidelity, the full centered-curvature budget, and
small velocity derivatives on the ORIGINAL occupation measure. Its
global velocity derivative norms are independent of the classical
native index, although they depend on the chosen fixed l.

These are nonnegative original-sender statements. Neither a frozen
posterior substitution nor a different physical row/law is used.

## 5. Exact remaining interface

The regularization changes velocity only. It does not by itself prove
a small bound for T F_l=(partial_t+v.grad_x)F_l on the original law,
and it does not transfer VSR10 to a hybrid kinetic reference future.
At a classical stage, differentiating the convolution introduces the
actual transport commutator with the receiving velocity, together with
receiver values of T F. Those terms require their own same-law proof.

The source/Palm route may be used to test that interface: the Student
increment kernel is an actual finite-intensity even original channel
after a structural prefactor, and its natural receiving law is exactly
the convolution used here. A final-count estimate pays FUTURE work on
its actual descendants; it does not alone pay the instantaneous source
work or replace those descendants by free reference trajectories.

VSR provides a legal regularized field for such a test. It is not a
claim that the transport/source gate or target estimate is closed.

Dependency: VSC v1,
native_velocity_smoothing_current_paid_at_original_senders.md,
Git blob 0e8dbfa7bfd2da5b545a44c4989a5ad0b2361f6d; NGB/NLA at the
exact hashes and prereward scopes cited there. The new curvature
duality and positive-kernel derivative argument are explicit above.
