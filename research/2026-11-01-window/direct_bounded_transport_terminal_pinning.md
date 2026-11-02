# Bounded transport uncertainty can pin a terminal lattice even with a full stable center

Date: 2026-11-02. Author: `/root/direct_route`.
Status: exact controlled-model obstruction; independent audit requested.
This strengthens CBO by retaining an infinite-activity stable velocity
center. It still changes X'=V to X'=C+b and is NOT an actual-row or
Holder counterexample.

## BTP1. Model and conclusion

Let C be a scalar symmetric stable process of any order 0<sigma<2,
with any fixed positive amplitude. More generally it is enough to have
a given adapted cadlag center with the conditional upper maximal bound

    P(sup_(s0<=s<=s0+h)|C_s-C_s0|>epsilon | F_s0)
                              <=C_* h epsilon^(-sigma).        (BTP1)

Consider the controlled spatial motion

    X'_s=C_s+b_s,       |b_s|<=r,

where r>0 is arbitrarily small but fixed. The control is adapted and
may depend on the prescribed terminal time T. For every sufficiently
small lattice spacing ell and every shift a there is such a control
with

    P(X_T in a+ell Z)>=1-C ell r^(-1-sigma).                    (BTP2)

The estimate is uniform in the initial state and the history before
the final control window. A constant stable C already suffices for
all conclusions; no existence assertion for a new state-dependent
row/control system is needed.

## BTP2. A continuous saturated feedback and its invariant cone

Put epsilon=r/4 and tau=ell/(2epsilon)=2ell/r, and assume tau<=T.
Use any bounded admissible control before s0=T-tau. At s0 record
C0=C_s0 and select a nearest lattice point a+k ell to

    X_s0+(T-s0)C0,

with a fixed Borel tie rule. This integer k is then kept fixed. Write
h_s=T-s and define

    Z_s=X_s+h_s C0-a-k ell,
    e_s=C_s-C0,
    Y_s=X_s+h_s C_s-a-k ell=Z_s+h_s e_s.

For s0<=s<T choose the saturated feedback

    b_s=-r sat(Y_s/(epsilon h_s)),
    sat(q)=max(-1,min(1,q)).                                    (BTP3)

Using the predictable version C_(s-) changes no dt integral. The
feedback is continuous and locally Lipschitz in X for every s<T;
on each compact subinterval its Lipschitz constant is integrable.
The center path is bounded on [s0,T] almost surely, and b is bounded.
Therefore the ordinary Caratheodory solution exists uniquely before
T and has a continuous terminal limit. No sign-at-zero convention or
differential inclusion is used.

Consider the event

    E={sup_(s0<=s<=T)|C_s-C0|<=epsilon}.

On E, |e_s|<=epsilon and

    Z'_s=e_s-r sat((Z_s/h_s+e_s)/epsilon)          for a.e. s.   (BTP4)

The shrinking interval |Z_s|<=epsilon h_s is forward invariant.
Indeed at its upper boundary Z=epsilon h, set A=epsilon+e in
[0,2epsilon]. The vector field there is

    -epsilon+A-r min(A/epsilon,1)<=-epsilon,

because r>=2epsilon. This is no larger than the derivative of the
upper boundary epsilon h. At the lower boundary the symmetric
inequality is >=epsilon, the derivative of -epsilon h. Scalar ODE
comparison with these absolutely continuous barriers proves the
claimed invariance even when e is merely measurable in time.

Initially |Z_s0|<=ell/2=epsilon tau by the nearest-point choice.
Consequently |Z_s|<=epsilon(T-s) throughout the final interval on E,
and continuity gives

    X_T=a+k ell.                                               (BTP5)

All jumps of the infinite-activity center are retained. The focal
coordinate Y may jump; the comparison is instead performed on the
absolutely continuous coordinate Z with the frozen C0.

## BTP3. Probability, overlap, and shared smooth data

By (BTP1),

    P(E^c | F_s0)<=C_* tau epsilon^(-sigma)
                              <=C ell r^(-1-sigma).

Together with (BTP5) this proves (BTP2). For two controls targeting
ell Z and ell/2+ell Z, the two lattices are disjoint. Their terminal
spatial common-mass overlap is at most C ell r^(-1-sigma), which tends
to zero. The same upper bound holds for the overlap of the full
terminal phase laws, because projecting a common submeasure preserves
its mass.

This can again use ONE smooth complementary datum:

    f_ell(x)=cos(2pi x/ell),
    U_0=1-f_ell+delta,       U_1=1+f_ell+delta.

At the first target lattice U_0=delta; at the second U_1=delta.
Both are at most 2+delta elsewhere. Hence their separate infimum
control expectations, for the SAME full stable center and the SAME
bound |b|<=r, satisfy at every common initial state

    inf_b E U_i(X_T)<=delta+C ell r^(-1-sigma),       i=0,1.     (BTP6)

Thus adding full stable refresh activity to the relaxed envelope model
does not restore a uniform complementary-data gap when a fixed nonzero
transport uncertainty remains. The countertest uses smooth bounded
initial data and adapted controls, not a future-dependent noise choice.

## BTP4. Exact scope

The actual research problem requires X'=V and a drift-free, even-row
velocity martingale. Here C is a genuine stable martingale, but the
transport is C+b. Reinterpreting V=C+b would alter its dynamics and
does not put the example in the actual class. This distinction is
essential and is the only target-level conclusion drawn here.

What BTP rules out is a scale-uniform transfer of CTO overlap through
an arbitrary bounded velocity/transport error, even if that error is
very small and even if the center has the full stable lower noise.
An actual envelope proof must keep more common-solution structure,
remove the transport relaxation quantitatively relative to the data
scale, or use a different receiving mechanism.

In particular this terminal test does NOT refute using CBH's FULL
actual complementary running sources jointly. Before replacing them
by lower envelope sums, those sources satisfy A_0+A_1=constant on the
same receiving ball. Pinning two terminal objectives does not make
both such running costs small over a fixed interval. That stronger
common-source structure is an explicitly remaining possible input.
