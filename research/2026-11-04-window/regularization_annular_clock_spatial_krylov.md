# Annular finite-activity extension of the lattice clock estimate

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: ACK. Status: complete auxiliary candidate; the proof is
an explicit modification of LCK, not a theorem for the infinite stable
small-mark component.

Input: `regularization_lattice_clock_spatial_krylov.md`, frozen blob
`3082050377f656297ae941eaa8c534b2b005c9ab`, and its BMK input.

## ACK1. Statement with a fixed dominating mark measure

Work in spatial and velocity dimension one. Let `0<epsilon<=1`. Let V
be a pure-jump martingale, with no continuous part and no drift, whose
predictable compensator is `n_t(dw)dt`. Assume, almost surely,

    n_t(dw)=n_t(-dw),
    n_t(dw)<=epsilon^(-2) nu_epsilon(dw),
    supp(nu_epsilon) subset {c_0 epsilon<=|w|<=C_0 epsilon},
    nu_epsilon(R)<=M,
    n_t(R)>=lambda epsilon^(-2).                    (ACK1)

Here `nu_epsilon` is a deterministic finite measure. It may be discrete
or continuous; no regularity of it is required. Constants `c_0,C_0,M,
lambda` are positive and fixed. The rate and its distribution among
marks can depend on the entire past and on an initial tag. The actual
kinetic position is `X_t=X_0+integral_0^t V_s ds`.

For deterministic initial phase, the same conclusion as LCK holds:

    E int_0^1 1_E(t,X_t)dt
       <=2 epsilon^2/lambda+C |E|^(1-1/q)             (ACK2)

for every Borel set of finite spacetime Lebesgue measure. More precisely
the occupation before the second jump has mass at most
`2 epsilon^2/lambda`; the remaining projected occupation has an L^q
density with a uniform bound, for some structural q>1.

The deterministic dominating mark measure is an actual hypothesis. It
cannot be removed from the proof merely because every realized jump
size is comparable to epsilon.

## ACK2. Conditional flight kernel

At any actual stopping birth tau, retain the actual starting state
`(x,v)`. Before the first next jump, V=v. If that jump has mark w and
occurs at relative time s, then before the second jump, at additional
age u, the state is

    t=tau+s+u,
    X_t=x+v(s+u)+wu.

The lower total-rate bound gives survival at most
`exp(-lambda s/epsilon^2)`. The deterministic measure upper bound gives
the joint next-time/mark domination

    P(S_1-tau in ds, Delta V_(S_1) in dw | F_tau)
       <=epsilon^(-2) exp(-lambda s/epsilon^2)
                                           ds nu_epsilon(dw).

After that jump the next-flight survival is at most
`exp(-lambda u/epsilon^2)`, conditionally on its own actual past.
Consequently, for a nonnegative test g, the conditional occupation on
the second flight is bounded by

    epsilon^(-2) int nu_epsilon(dw) int_(s,u>=0)
       exp(-lambda(s+u)/epsilon^2)
       g(tau+s+u,x+v(s+u)+wu) ds du.                  (ACK3)

For each fixed nonzero w, the change

    ell=s+u,
    y=v ell+wu

has absolute Jacobian |w|. Hence the kernel in `(ell,y)` is

    epsilon^(-2) exp(-lambda ell/epsilon^2)
       int [1/|w|] 1_{y-v ell lies strictly between 0 and w ell}
                                                nu_epsilon(dw).

By ACK1 it is at most

    [M/c_0] epsilon^(-3) exp(-lambda ell/epsilon^2)
                      1_{|y-v ell|<C_0 epsilon ell}. (ACK4)

The passage to ACK3 is where the fixed dominating measure is used.
It keeps w as an independent integration variable when making the
fixed-w change of variables. A predictable moving atom `delta_(w_s)`
does not meet this step unless a deterministic finite measure dominates
all its locations. A formal fixed-w Jacobian without this domination
would be invalid.

## ACK3. Actual birth measure and BMK scale

Partition the occupation after the second jump at actual births as in
LCK3. Campbell's formula reads

    E sum_(j>=1) F(S_j,X_(S_j),V_(S_j))
       =E int_0^1 int F(s,X_s,V_s+w) n_s(dw)ds.

The total rate is at most `M epsilon^(-2)`, and every source velocity
shift is at most `C_0 epsilon`. Therefore ACK4 bounds the regular
occupation by

    C epsilon^(-5) int_0^1 ds int_0^(1-s) d ell
       exp(-lambda ell/epsilon^2)
       E int 1_{|y-X_s-ell V_s|<2C_0 epsilon ell}
                                              g(s+ell,y)dy. (ACK5)

The actual covariance and fourth moment satisfy

    (lambda c_0^2)/2 <= (1/2) int w^2 n_s(dw)
                                     <=(M C_0^2)/2,
    int w^4 n_s(dw)<=M C_0^4 epsilon^2.               (ACK6)

BMK therefore supplies a uniform copied-phase L^p bound at a single
fixed age `h_0=C_1 epsilon^2`, where C_1 is structural. To meet BMK's
normalization that its maximum jump parameter be at most one, first
replace `(X,V)` by `(X,V)/max(C_0,1)` and use `R=epsilon`. This is a
fixed structural rescaling: it preserves ordinary time and the kinetic
identity, and changes the covariance bounds and spatial L^q norm only
by structural factors. In particular it leaves the specific
pre-second-jump remainder bound `2 epsilon^2/lambda` unchanged.

The projection of that same copied phase by `x+ell v` has Gaussian
spatial width comparable to `epsilon(ell+h_0)`. On the wedge in ACK5
its density is at least a structural multiple of
`[epsilon(ell+h_0)]^(-1)`. Hence the domination and lag weight are
precisely LCK12--15, with changed structural constants:

    w_epsilon(ell)=C epsilon^(-4)(ell+h_0)
                                   exp(-lambda ell/epsilon^2),
    int_0^infinity w_epsilon(ell)d ell<=C.            (ACK7)

The velocity-moment interpolation gives
`q=(3p-1)/(p+1)>1`; the shear `x+ell v` preserves the phase L^p norm
and the velocity second moment. Minkowski and the change of source time
to target time `t=s+ell` prove the L^q density assertion. The same
conditional mean waiting-time bound as in LCK gives the stated remainder.

## ACK4. Stable-annulus specialization and its limit

Fix `0<c<C<infinity`. The diffusive normalization of a stable annulus
has compensator

    n_t(dw)=epsilon^(sigma-2) k_t(w)|w|^(-1-sigma)
                      1_{c epsilon<=|w|<=C epsilon}dw,
    0<lambda_0<=k_t(w)=k_t(-w)<=Lambda_0.             (ACK8)

It meets ACK1 with the deterministic measure

    nu_epsilon(dw)=Lambda_0 epsilon^sigma
                 |w|^(-1-sigma)1_{c epsilon<=|w|<=C epsilon}dw,

whose mass is fixed. Thus ACK2 holds uniformly for this annular process
with arbitrary predictable increment-even k_t.

This is a result for a process whose ENTIRE velocity noise is in that
one finite annulus. Keeping an additional smaller-jump process changes
the flight formula in ACK3. Suppressing the full infinite-activity lower
part is not a bounded-likelihood deletion, so ACK8 is not a transfer to
the original stable-like target. The constants also deteriorate as the
annular ratio c/C tends to zero. No infinite-activity passage or target
Holder estimate is asserted.

