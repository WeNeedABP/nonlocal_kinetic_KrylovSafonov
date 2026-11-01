# Fractional regularity refinements of hypersurface excursion exclusion

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: auxiliary companion to the independently audited SHE theorem;
independent audit requested. The SHE core is unchanged.
These refinements concern regular transverse surfaces, not arbitrary
Borel conditional hyperplane fields.

## FHE1. Actual-law assumptions retained

Use exactly SHE1's existing kinetic law (X,V): X'=V, zero canonical
velocity drift, no continuous velocity martingale, predictable even
jump rows, a global stable upper bound with order 0<sigma<2, and a
uniform stable lower floor for sufficiently small marks. Localize
source states to a compact phase-time patch Q inside the domain and
retain the common future margin and enlarged compact patch of SHE2.

The actual maximal estimate is, for fixed a>0,

    P(sup_(0<=u<=delta)|V_(tau+u)-V_tau|>a r | F_tau)
        <=C_a delta r^(-sigma).

All selected jumps, future laws, and occupations below belong to
this SAME actual law. No Markov or endpoint-density hypothesis is
added. Successful-interval packing is exactly the one established
in SHE5: a strictly positive F throughout each successful interval
prevents any later level-zero source from occurring inside it.

## FHE2. Subcritical order: C^(m,beta) transverse surfaces

Assume 0<sigma<1. Let m>=1 be an integer, 0<beta<=1, and

    (m+beta)sigma>=1.

Suppose F is locally C^(m,beta) in all its time, position and velocity
variables: derivatives through order m are continuous and the order-m
derivatives are locally beta-Holder. For beta=1 this means locally
Lipschitz order-m derivatives; order m+1 derivatives are not assumed.

Then

    rho({F=0, |grad_v F|>0})=0.                      (FHE1)

When an integer k already obeys k sigma>=1, SHE's C^k statement
remains available. The present refinement is useful when the
fractional threshold is strictly below the next integer, and at
integer thresholds when the top regularity is C^(k-1,1).

### Vanishing jets through order m

Set T=partial_t+v.grad_x and H_j=T^jF. As in SHE3, V is pure-jump
BV and V'=0 almost everywhere. For j<=m-1, H_j is C^1, and the
localized BV composition has a.e. derivative H_(j+1).

The level-set derivative argument can therefore be iterated one step
farther than needed in the integer SHE proof:

    H_1=...=H_m=0
         at almost every actual source time with F=0. (FHE2)

It is NOT necessary to differentiate H_m. The predictable
failed-jet indicator has zero dt occupation, and annular compensation
excludes its occurrence at selected source jumps, exactly as in SHE3.

### Postjump Taylor coefficients

At a good source z=(t,x,v), choose SHE's cone-annulus of radius r
aligned with grad_v F, with norm at least eta on the source patch.
Uniform differentiability in velocity gives

    F(t,x,v+w)>=eta r/2.

For 1<=j<=m-1, H_j has a bounded velocity derivative, so

    |H_j(t,x,v+w)|<=C r.

The top jet H_m is beta-Holder on the compact patch. Its coefficients
are bounded polynomials in v multiplying derivatives of F of order
at most m, so

    |H_m(t,x,v+w)|<=C r^beta.

These statements use the vanishing PRE-jump jets in FHE2. Along the
constant-postvelocity free path, Taylor's formula with a Holder
mth derivative gives

    |F(t+u,x+u(v+w),v+w)-F(t,x,v+w)|
       <=C[r u+r^beta u^m+u^(m+beta)],  0<=u<=1.     (FHE3)

If m=1 the lower-jet sum is empty; retaining the harmless r u term
keeps one formula. For beta=1 the Taylor remainder is O(u^(m+1))
by the Lipschitz bound on the mth derivative.

### Stable scale and packing

Take delta_r=c r^sigma. Dividing the three terms in FHE3 by r gives

    c r^sigma,
    c^m r^(m sigma+beta-1),
    c^(m+beta)r^((m+beta)sigma-1).

All exponents are nonnegative, since

    m sigma+beta-1
       =[(m+beta)sigma-1]+beta(1-sigma)>=0.

Choose the future noise threshold a first, then c and r0, as in
SHE4. The noise changes phase position and velocity by at most
a r u and a r, respectively, and F is locally Lipschitz. Thus on
the actual success event,

    F(t,X_t,V_t)>=eta r/4>0
                       for tau<=t<=tau+c r^sigma.

At the critical equality (m+beta)sigma=1, the last deterministic
term is paid by c^(m+beta). The success probability is at least 1/2.
Lower cone intensity and successful length cancel their r powers.
The disjoint-all-scales argument of SHE5 proves FHE1.

## FHE3. Order at least one: Holder moving hyperplanes

Assume 1<=sigma<2. Let 0<gamma<=1 satisfy

    gamma sigma>=1.

Suppose n(t,x) is an R^d-valued locally gamma-Holder function and
c(t,x) is scalar locally gamma-Holder. Let

    F(t,x,v)=n(t,x).v-c(t,x).

Then

    rho({F=0, |n(t,x)|>0})=0.                       (FHE4)

No time or position derivative of n,c is assumed. In particular the
critical sigma=1 case allows locally Lipschitz coefficients.

On a compact source patch, bound |v|, |n|, |c| and their Holder
constants, and restrict |n|>=eta. The predictable cone-annulus
aligned with n gives the EXACT jump displacement

    F(t,x,v+w)=n(t,x).w>=3 eta r/4.

After that jump, on the actual noise event with threshold a r,
velocity stays uniformly bounded on the patch and

    |X_(tau+u)-X_tau|<=C u.

Hence the time-position coefficient increments are bounded by
C u^gamma. Since the postvelocity is also bounded, direct
subtraction gives

    |F(tau+u,X_(tau+u),V_(tau+u))
                     -F(tau,X_tau,V_tau)|
        <=C u^gamma+C a r.                          (FHE5)

Take u<=c0 r^sigma. The first term divided by r is at most

    C c0^gamma r^(gamma sigma-1).

It is uniformly small by choosing c0 and r0; equality
gamma sigma=1 is paid by c0^gamma. Choose a sufficiently small
and then c0 so the actual maximal estimate gives conditional
success probability at least 1/2. Thus the successful interval
stays strictly off the hyperplane. The same predictable cone count
and all-scale packing prove FHE4.

There is no jet induction in this case. The critical regularity
is paid directly by time-position variation on the stable time
scale. The coefficient continuity also guarantees the required
left-limit value at every later selected source.

## Scope

Both results exclude the ENTIRE regular zero surface locally, and
therefore any Borel carrier subset of it, without any separate
factorization of that subset. Their constants and usable scales
depend on the local regularity constants and the velocity normal.

For a graph v=b(t,x), choose a scalar component
F=v_i-b_i(t,x), or a receiving normal n(t,x).v-c(t,x).
This does not supply a uniform approximation principle for a Borel
graph: neither its regularity constants nor a transverse normal
are controlled by such an approximation. The unrestricted target
remains open.

