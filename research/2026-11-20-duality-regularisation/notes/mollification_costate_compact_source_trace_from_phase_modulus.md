# A two-sided compact source trace for the global union costate

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **CTR34**.
Status: conditional on the exact TDM native phase comparison,
proved below from the already available union value and baseline
supersolution. This removes a space-time compact trace defect up
to its honest O(tau) floor. It does not remove the common time
level or assert an initial-time point trace.

Complete inputs read: TDM34
**43afa6091f14aae41fa36271ed6ea1facb5b59d5**; UCO34
**c4f8463fba3cdaf25e23a1486ad0afadf7c4086a**; UVC34
**fcca89154a3e20d23530560847576b2d00263626**; GOC34
**b6a1c46483001788ec0759b01f75c2ca90599b78**; CHR34
**4adc29c90fbab037f825ed741000e789417ba582**; and CAT34
**e5f2ec304ea9b05755a28c0a556ba523a565c88a**. The new step is
strong time compactness of phase averages, followed by the
native same-time phase modulus. No adjoint density estimate is
assumed.

## 1. Keep alpha and the actual positive observer age fixed

Fix alpha>0 sufficiently small, a positive age e, and
2alpha<beta<min(1,sigma), exactly as in TDM. Let the native boxes
expand with index j. For each j retain ONE actual set of first
variations f_i,j, multiplier tau_j with tau_j/alpha<=K, and full
native fields F_i,j. Let psi_j denote the union of finite-upper,
finite-annulus values for THESE data. No supremum is taken over
different posterior fields.

Pass to a subsequence so that tau_j tends to tau_alpha. The
global receiving growth is

    |psi_j(t,x,v)|<=C(1+|x|^beta+|v|^beta).             (C1)

The running gauge g_j=f_j+tau_j chi A_j-tau_j F_j has the same
bound on the live source box. These constants are uniform in j.

The union is the increasing limit of finite values on nested
annuli and increasing upper rows. Their GOC equations imply

    (partial_t+v.grad_x+L_ell)psi_j+g_j<=0             (C2)

in distributions in the source box. To justify C2, pass through
the monotone finite-value limit against a compact test. C1 and
beta<sigma dominate the full nonlocal tail. The nonnegative
Bellman penalty has been dropped, not identified with zero.

UVC's fast symmetric split also gives midpoint concavity in v
at every source whose two receivers remain inside the box. All
finite-continuation and true-exit qualifications in UVC remain.

## 2. Weak kinetic rigidity works at fixed alpha as well

C1 gives a local weak-star subsequence. Since every fixed source
and mark compact eventually lies inside the box, the velocity
concavity passes to that weak limit. Its two-sided sublinear
growth forces velocity independence. Passing C2 to distributions
then gives, as in CHR,

    partial_t a+v.grad_x a+g_infinity(t,x,v)<=0,
    |g_infinity|<=C(1+|x|^beta+|v|^beta).

Testing at velocities R e and dividing by R, then sending R to
infinity and repeating with -e, forces spatial independence.
Thus every selected weak limit has the form

    psi_infinity(t,x,v)=a_alpha(t).                    (C3)

Nothing in this argument requires alpha itself to tend to zero:
it requires only the fixed sublinear growth ceiling beta<1 and
the moment ceiling beta<sigma. The original source term remains
inside g_infinity throughout.

## 3. Every nonnegative compact phase average is uniformly BV

Let phi>=0 be a smooth compact phase test with integral one.
For all sufficiently large j its support is in the source box.
Set

    b_j(t)=int psi_j(t,x,v)phi(x,v)dx dv.

Pair C2 with phi. The exact distributional sign is

    b_j'(t)<=int psi_j v.grad_x phi
                    -int psi_j L_ell phi-int g_j phi<=C_phi. (C4)

The full second integral is legitimate: outside the compact
velocity support, L_ell phi decays like |v|^(-d-sigma), and C1
has exponent beta<sigma. The true exterior value of psi_j is
part of this integral. There is no artificial velocity cutoff.

On any compact time interval I strictly inside (0,T_*), b_j is
uniformly bounded. C4 means b_j-C_phi t has a nonincreasing
representative. Consequently

    TV_I(b_j)<=2 sup_I |b_j|+2 C_phi |I|.                (C5)

Helly compactness, or elementary compactness of bounded monotone
functions, gives strong L1(I) convergence along a subsequence.
C3 identifies its unique possible limit with a_alpha(t). Hence

    b_j -> a_alpha strongly in L1(I).                    (C6)

This is the additional fact that weak space-time convergence
alone did not provide. It uses the SIGN of the actual baseline
supersolution and does not require absolute control of its
positive curvature penalty. A countable diagonal choice covers
the compact averaging tests used below.

## 4. The same-time native modulus gives a two-sided compact trace

For starts in a fixed phase compact, TDM gives, with D<=1,

    |psi_j(t,z)-psi_j(t,z')|
      <=C_K[C_e D+(tau_j/alpha)D^(alpha/(1+sigma))
                               +tau_j(1+D)]+o_j(K,D).   (C7)

Its limit order is essential: alpha,e,D and the start compact
are fixed while j tends to infinity. The o_j includes all real
exit, restoration-noise, cutoff and classical approximation
debts from TDM. It is uniform in t and in the finite control
upper row. The O(tau_j) term is the rough original-source price.

Fix a small D and a finite D-net of a compact K. Around each
net point take a nonnegative smooth phase average supported in
its D-ball. C7 compares that point value to its average with
the displayed error. C6 makes the finitely many averages converge
strongly in L1(I) to the SAME a_alpha. Apply C7 once more to
reach every point in K. It follows that

    limsup_j int_I sup_(z in K)|psi_j(t,z)-a_alpha(t)|dt
      <=C_(K,I)[C_e D+K D^(alpha/(1+sigma))+tau_alpha]. (C8)

Now, and only now, let D tend to zero at the fixed alpha,e.
The first two terms vanish. Therefore

    limsup_j int_I sup_(z in K)|psi_j(t,z)-a_alpha(t)|dt
                                           <=C_(K,I) tau_alpha. (C9)

The finite values and their union have the measurable spatial
representatives used in TDM; alternatively use essential sup
and its phase-continuous-up-to-floor representative. The finite
net proof is exactly what is required to obtain a bound uniform
over compact starting sources, rather than only pointwise almost
everywhere in phase.

## 5. Arbitrary actual compact source measures are now allowed

Let nu_j(t,dz) be ANY nonnegative source measures, supported in K,
whose mass at almost every t is at most one. They may be the
actual optimized cohort, a stopped subcohort, or point masses
depending on t and j. No density or time regularity is required.
Equation C9 immediately gives

    limsup_j int_I int_K |psi_j(t,z)-a_alpha(t)|nu_j(t,dz)dt
                                           <=C_(K,I) tau_alpha. (C10)

This is a legitimate compact actual-source trace, and it is
two-sided. It does not come from replacing nu_j by Lebesgue
measure; the uniform phase comparison and strong time averages
were proved first.

For tau_alpha=O(alpha), the honest error is O(alpha). If another
quantity has scale alpha^2 d_alpha^2 with d_alpha=alpha^(-kappa),
kappa>1/2, this error is smaller on FIXED compact sources, after
the prescribed fixed-alpha box passage. The constants and
source-tail removal still have to be retained if the actual
positions are allowed to escape with the growing allowance.

## 6. What is still open

C9--10 do not give a point trace at t=0 or at an arbitrary
exceptional physical time. The one-sided BV bound permits a
thin initial downward layer; no unjustified uniform two-sided
time modulus has been inserted. Any initial-anchor use needs
its own dynamic or resource argument.

They also do not say a_alpha=0. THP34 shows exactly why a
phase-flat dual value can carry a nonzero common time level
even with the strict normalized multiplier from SHM. Passing
the original bounded source as merely an O(alpha) error and
then discarding that level would still leave a genuine gap.

Finally, C10 for the UNION value does not by itself identify
it with CAT's attained finite GOC costate on another law.
UCO's quantified same-test value gap is the available bridge;
any martingale/energy transfer must keep that gap and its
conditional verification. The theorem's remaining obligation
is now a source-aware common-level/initial-contact argument,
not a generic phase-density assumption or an unproved compact
space-time value trace.
