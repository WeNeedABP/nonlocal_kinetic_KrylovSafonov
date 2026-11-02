# Exact kinetic triple transport and the sharp midpoint jump obstruction

Date: 2026-11-02. Author: `/root/direct_route/audit_ock`.
Status: proved algebraic and coupling obstruction. This does not refute
the Holder target or a triple argument that pays the identified defect
using additional solution-dependent information.

## TPM1. The transport identity

For a classical solution f and a scalar parameter tau, put

    F(t,x,v;h,tau)=f(t,x+tau h,v+h)
                       +f(t,x-tau h,v-h)-2f(t,x,v).

Write z_+,z_-,z_0 for these three bases, `T=partial_t+v.grad_x`, and
let H denote the original PDE source. Direct differentiation gives

    (T+partial_tau)F
       =L_(K+)f(z_+)+L_(K-)f(z_-)-2L_(K0)f(z_0)
                              +H(z_+)+H(z_-)-2H(z_0). (TPM1)

Indeed the two transport discrepancies are
`-h.grad_x f(z_+)+h.grad_x f(z_-)=-partial_tau F`.
An interior contact in tau can therefore pay this commutator exactly
through the tau derivative of its test. This valid transport identity
does not by itself supply a legitimate nonlocal contact comparison.

## TPM2. Receiver geometry imposes more than midpoint velocities

After simultaneous jumps w_+,w_-,w_0, the velocity receivers remain a
midpoint triple only if

    w_0=(w_++w_-)/2,
    h'=h+(w_+-w_-)/2.                              (TPM2)

Positions do not jump. If tau is fixed and nonzero, preserving the
displayed triple requires `tau h'=tau h`, hence `h'=h` and
`w_+=w_-=w_0`. Thus all three rows would have to be identical.

If tau is also allowed to change, one still needs `tau' h'=tau h`.
In d=1 and tau h nonzero this sets `tau'=tau h/h'`, with h'=0 forbidden;
it need not remain in a bounded or positive admissible tau interval.
In d>=2, a nonzero tau h requires h' parallel to h. Hence
`w_+-w_-` is parallel to h and their projections perpendicular to h,
including that of w_0, must be identical. Unequal scalar stable
amplitudes already violate this necessary projected-marginal condition.

The independent phase-offset parameterization

    G(t,x,v;Y,H)=f(t,x+Y,v+H)+f(t,x-Y,v-H)-2f(t,x,v)

removes this extra scalar-tau restriction. Its identity is
`(T+H.grad_Y)G=the same collision/source combination`.
However its velocity receivers still require the midpoint relation
in TPM2. The next obstruction applies even to this enlarged family.

## TPM3. Sharp constant-row midpoint feasibility threshold

Let `nu(dw)=|w|^(-d-sigma)dw`, 0<sigma<2. Give both endpoint jump
coordinates the row lambda nu, and the center coordinate the row
Lambda nu. All are admissible rows in the original structural class.
There is a joint Levy measure with these three nonzero coordinate
marginals, allowing zero-coordinate jumps, and supported on TPM2
ONLY IF

    Lambda/lambda <= 2^(max(1-sigma,0)).             (TPM3)

This condition is also sufficient for these constant rows.
In particular, for sigma>=1 any strict amplitude contrast prevents
such a midpoint coupling. For sigma<1 the displayed finite threshold
still excludes arbitrary contrast.

Here is a direct proof for arbitrary joint Levy measures; no joint
homogeneity or joint stable-law assumption is made. Let
`M=max(|w_+|,|w_-|,|w_0|)` and `S_d=|S^(d-1)|`. For a coordinate i
with marginal amplitude a_i, its critical moment on a joint annulus
satisfies

    I_i(epsilon,R):=integral_(epsilon<M<R)|w_i|^sigma dPi
              =a_i S_d log(R/epsilon)+O_(d,sigma)(sum_j a_j). (TPM4)

The error is uniform in epsilon,R and Pi. The extra part with
`|w_i|<=epsilon` is at most
`epsilon^sigma Pi(M>epsilon)<=C sum a_j`. The missing part with
`|w_i|<R` but M>=R is at most `R^sigma Pi(M>=R)<=C sum a_j`.
This uses only the marginal tail bound and proves TPM4.

For sigma<=1, subadditivity gives
`|w_0|^sigma<=2^(-sigma)(|w_+|^sigma+|w_-|^sigma)` on TPM2.
For sigma>=1, convexity gives the same statement with coefficient
one-half. Integrate over the joint annulus, insert TPM4, and let its
logarithmic width tend to infinity. The result is exactly TPM3.

Sharpness is explicit. For sigma>=1, synchronous endpoint jumps
`w_+=w_-=w` yield center row lambda nu, the largest allowed amplitude.
For sigma<=1, use the two axis channels `(w,0)` and `(0,w)`, each with
intensity lambda nu in its nonzero endpoint; their mean has total
amplitude `2^(1-sigma)lambda`. In either regime, antithetic jumps
`(w,-w)` with intensity lambda nu have both required endpoint rows
and zero center row. Convex mixtures with this antithetic coupling
give every center amplitude from zero to the stated maximum.

## TPM4. Every soft midpoint defect has stable-order activity above threshold

Suppose the contrast is STRICTLY above TPM3, and now allow ANY joint
Levy coupling of the three prescribed rows. Define its defect

    D=w_0-(w_++w_-)/2,       |D|<=2M.

There is a structural c>0 such that, for sufficiently large fixed L,
uniformly in every scale epsilon>0 and every such coupling,

    integral_(epsilon<M<L epsilon) |D|^sigma dPi >= c log L. (TPM5)

For sigma<=1, apply subadditivity to
`w_0=D+(w_++w_-)/2`. Together with TPM4 it gives a leading coefficient
`[Lambda-2^(1-sigma)lambda]S_d log L` minus a structural constant.
For sigma>=1, Minkowski on the finite joint annulus gives

    ||D||_(L^sigma(Pi;annulus))
       >= I_0^(1/sigma)-(I_+^(1/sigma)+I_-^(1/sigma))/2.

By TPM4, for large L the right side is at least
`(1/2)(Lambda^(1/sigma)-lambda^(1/sigma))(S_d log L)^(1/sigma)`.
This proves TPM5 in both regimes. The constants may depend on the
strict contrast gap, as they must.

Taking annuli of arbitrarily large logarithmic width below a fixed
radius proves

    integral_(M<1)|D|^alpha dPi=infinity,
                                      0<alpha<=sigma. (TPM6)

For alpha=sigma this follows directly from the diverging critical
moment. For smaller alpha use |D|<=2 on the specified region.

## TPM5. A regularized Holder defect has a uniform divergent cost

For 0<alpha<sigma define

    phi_delta(D)=(delta^2+|D|^2)^(alpha/2)-delta^alpha.

At zero defect its gradient is zero. For every delta>0 its joint jump
generator is therefore simply the finite nonnegative integral of
phi_delta(D). It is finite by its quadratic behavior near zero and
alpha<sigma at the large-mark tail. Uniformly over ALL couplings,
including those chosen depending on delta,

    integral phi_delta(D)dPi >= c_alpha delta^(alpha-sigma). (TPM7)

To see this, use TPM5 on `delta<M<L delta`, choosing L structurally
large. The part with |D|<=delta costs at most
`delta^sigma Pi(M>delta)<=C sum a_i` in the critical sigma moment.
Enlarge L once so that the remaining part with |D|>delta retains a
strictly positive critical moment. On that part |D|<=2L delta and

    phi_delta(D)>=c_alpha |D|^alpha
          >=c_alpha (2L delta)^(alpha-sigma)|D|^sigma.

This proves TPM7. Thus a vanishing midpoint-defect penalty cannot be
declared a negligible contact error: its generator diverges at least
at this rate. A negative solution-dependent term might conceivably
pay it, but such a payment would be a new load-bearing argument.

## TPM6. Exact scope

TPM1 is a correct three-point transport cancellation. TPM3 and TPM7
show why the obvious exact or softly imposed midpoint jump comparison
does not work uniformly for the arbitrary row class. They concern
actual admissible constant endpoint/center rows and all their joint
Levy couplings, rather than an arbitrary test pair barrier.

The obstruction does not rule out a different triple geometry, a
non-coupling viscosity argument, or a proof using the separate row
energies in CCE to pay the defect. No classical solution counterexample
to the target is constructed here.
