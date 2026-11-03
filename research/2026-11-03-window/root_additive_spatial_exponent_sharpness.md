# The additive spatial exponent is an upper ceiling for the exact target

Date: 3 November 2026. Author: /root.
Status: complete elementary benchmark; independent audit requested.

Write sigma=2s. Even for one fixed constant stable kernel, no estimate
of the exact target's form can hold with Euclidean exponent

                         alpha>sigma/(1+sigma).

This does not refute the target, which asks for SOME positive
structural exponent. It supplies an explicit classical bounded-data
family showing that the endpoint pursued in the proper-class
theorems is the largest possible exponent for that form of estimate.
No claim about endpoint failure is made.

## ASX1. One fixed ellipticity tuple and one fixed row

Fix arbitrary d>=1, sigma in (0,2), and 0<lambda<=Lambda. Choose
one number k_0 in [lambda,Lambda] and keep it fixed throughout. Let

    K(t,x,v,v') = k_0 |v'-v|^(-d-sigma).

This kernel satisfies every row hypothesis of the authoritative
target, including increment evenness. It is independent of all
base variables. No ellipticity ratio or structural parameter varies
along the family.

Choose a fixed real chi in C_c^infty(R^d), with chi(0)=1, and put

    (L_1 chi)(u)
      = (1/2) int [chi(u+w)+chi(u-w)-2chi(u)]
                                   |w|^(-d-sigma) dw.

The integral is absolutely convergent and bounded uniformly in u:
small marks are bounded by ||D^2 chi||_infinity |w|^2 and large
marks by 4||chi||_infinity. Hence

    ||L_1 chi||_infinity
       <= C_(d,sigma)(||D^2 chi||_infinity+||chi||_infinity).
                                                        (ASX1)

## ASX2. Smooth stationary family with uniformly bounded forcing

For 0<r<1 define, on the ENTIRE required bounded-exterior domain,

    f_r(t,x,v)
       = r^sigma chi(v/r) cos(x_1/r^(1+sigma)).       (ASX2)

These functions are smooth and independent of time; they satisfy
the admitted classical convention, are defined for all velocities,
and are bounded on D. Their exterior norm is

                  M_r<=r^sigma ||chi||_infinity.

Exact stable scaling gives

    L_v f_r(t,x,v)
       = k_0 (L_1 chi)(v/r) cos(x_1/r^(1+sigma)),

whereas

    v dot grad_x f_r
       = -(v_1/r) chi(v/r) sin(x_1/r^(1+sigma)).

Define the forcing by the exact equation,

    h_r = (partial_t+v dot grad_x)f_r-L_v f_r.        (ASX3)

Since u_1 chi(u) is bounded and ASX1 holds,

    ||h_r||_(L^infinity(Q))
       <= ||u_1 chi(u)||_infinity+k_0||L_1 chi||_infinity
       =: C_chi < infinity,                         (ASX4)

uniformly in r. The same estimate even holds on the larger full
velocity domain. There is no residual error, altered row, or
uncontrolled boundary forcing in this construction.

## ASX3. The exact interior Holder quotient

Take t=3/4 and v=0. For all sufficiently small r, both x=0 and
x=pi r^(1+sigma)e_1 lie in B_(1/2). Their function values differ by
exactly 2r^sigma. Their Euclidean space-time-velocity distance is
pi r^(1+sigma). Consequently

    [f_r]_(C^alpha((1/2,1)xB_(1/2)xB_(1/2)))
       >= 2 pi^(-alpha) r^[sigma-alpha(1+sigma)].    (ASX5)

If alpha>sigma/(1+sigma), the exponent of r is negative and the
right side tends to infinity. Meanwhile M_r+||h_r||_infinity is
uniformly bounded by ASX4. Thus for this ONE fixed structural tuple
and fixed row, no finite constant C can satisfy the requested form
of estimate at such an alpha.

For conventions in which alpha>1 means a differentiable Holder
space rather than the direct difference quotient, apply the same
argument first at any intermediate exponent in
(sigma/(1+sigma),1). A stronger classical C^alpha norm controls
that intermediate norm on the fixed cylinder. Therefore the ceiling
also covers those conventions without relying on an exponent-above-
one difference-quotient definition.

## ASX4. Exact implication for the research target

The target remains a positive-exponent existence problem. This
family excludes only exponents above the kinetic spatial ceiling;
it does not exclude any exponent at or below that ceiling. In
particular it is compatible with the proper-class subendpoint
theorems and with an endpoint theorem under additional assumptions.
All definitions and quantifiers of the original target are retained.

Source of the target: `../../launch_message.txt`, unchanged blob
524f80602f92cc3a7529e4dff5a6d3a849de0c50. The proof above is a direct
scaling computation and requires no external regularity theorem.
