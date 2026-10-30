# Scalar-cutoff weak limits need not converge in terminal spatial total variation

Date: 2026-10-30. Author: `/root/fixed_cutoff`.
Status: complete auxiliary construction; independent audit requested.
This is a countertest to a strong endpoint approximation premise, NOT
to the classical Holder target or to fixed-cutoff spatial-tag exclusion.

## ETV1. Exact statement

Fix d>=1, 0<sigma<2, a0>0 and a terminal time T>0. There is one fixed
epsilon in (0,a0/2), and globally defined smooth-in-phase, increment-even
multipliers k_delta in [a0-epsilon,a0+epsilon], such that

    k_delta(t,x,v,w)=a0 whenever |w|>=delta.

Their conservative actual kinetic laws, from ANY one fixed initial
probability law, admit couplings to the free scalar a0-stable kinetic
law with

    E sup_(t<=T)|V_t^delta-V_t^0| <= C epsilon delta,
    E sup_(t<=T)|X_t^delta-X_t^0| <= C epsilon delta^(1+sigma).
                                                               (ETV1.1)

Nevertheless, for all sufficiently small delta,

    ||Law(X_T^delta)-Law(X_T^0)||_TV >= c_* epsilon>0.   (ETV1.2)

Here ||mu-nu||_TV=sup_(|g|<=1)|integral g d(mu-nu)|; if total variation
is defined by a supremum over sets, divide the displayed lower bound by
two. All constants are independent of delta and the initial law. The
initial law can, in particular, be a fixed smooth compact phase density.

The coefficient perturbation consists of ONE spatial Fourier frequency,
ONE smooth mark annulus below delta, and ONE terminal time burst. This
lies inside the already studied sparse Fourier proper classes, rather
than constructing a new irregular classical solution.

## ETV2. The explicit kernel

Choose nonzero functions

    rho in C_c^infinity({z:1/2<|z|<1}),
    rho(z)=rho(-z), 0<=rho<=1,
    theta in C_c^infinity((0,1)), 0<=theta<=1.

Choose rho so its support is not contained in the hyperplane z_1=0;
an ordinary nonzero radial bump does this. Set

    H_delta=delta^sigma,     xi_delta=delta^(-1-sigma),
    h=T-t,
    psi_delta(t,x,v)=xi_delta [x_1+(T-t)v_1],

    k_delta(t,x,v,w)=a0+epsilon theta(h/H_delta)
                              cos(psi_delta(t,x,v))rho(w/delta).
                                                               (ETV2.1)

Take H_delta<T/2. The perturbation is active only between T-H_delta
and T, and only for delta/2<|w|<delta. It is even in w and stays in
the fixed stated ellipticity interval. All phase derivatives exist
and are bounded for each fixed delta. Time derivatives are continuous
locally in phase; no global time-derivative bound is needed.

The physical generator is

    A_delta= v.grad_x + (1/2) integral D_w f k_delta nu(dw),
    nu(dw)=|w|^(-d-sigma)dw.

Use the globally positive additive Levy multiplier
a0-epsilon rho(w/delta), plus independent proposals of intensity
2 epsilon rho(w/delta)nu(dw)dt. This proposal intensity is finite.
Accept a proposal under the actual law with probability

    [1+theta((T-t)/H_delta)cos(psi_delta(t,X_(t-),V_(t-)))]/2.

This literal finite-proposal recursion gives a conservative actual law,
with zero symmetric-truncation velocity drift and no continuous velocity
martingale. Its initial law is the prescribed one. No existence theorem
for a general measurable infinite-activity coefficient is being assumed.

## ETV3. A direct coupling proves weak scalar convergence

On the same additive noise and proposal process, construct the scalar
law by accepting every proposal with probability 1/2, using the SAME
uniform variable as the actual acceptance. Its additive baseline plus
its constant accepted rate has exactly multiplier a0.

The laws coincide until the terminal burst. Let N_dis count proposals
accepted by exactly one law. Conditional on the past, their acceptance
thresholds differ by at most theta((T-t)/H_delta)/2. Therefore

    E N_dis <= epsilon delta^(-sigma) R_rho H_delta B_theta
              =epsilon B,
    R_rho=integral rho(z)|z|^(-d-sigma)dz,
    B_theta=integral_0^1 theta(u)du,
    B=R_rho B_theta>0.                               (ETV3.1)

Every discrepant jump has magnitude at most delta. Between such jumps
the velocity difference is constant, since both laws use the same
additive noise and common accepted jumps. Hence pathwise

    sup_t |V_t^delta-V_t^0|<=delta N_dis,
    sup_t |X_t^delta-X_t^0|<=H_delta delta N_dis.

This proves (ETV1.1). In particular the full kinetic path laws converge
weakly to the scalar law, and the initial bit is retained too if an
additional initially measurable tag is carried. This assertion does
not make that bit readable from the limiting position.

The same coupling gives, for ANY bounded path test F with |F|<=1,

    |E_delta F-E_0 F|<=2 epsilon B.                   (ETV3.2)

This bound is only order epsilon, not a claim that path total variation
tends to zero with delta. It will pay a uniform quadratic remainder in
the exact terminal Fourier calculation.

## ETV4. Backward scalar test and the exact response

Let c_(d,sigma)>0 be defined by

    integral [1-cos(eta.w)]|w|^(-d-sigma)dw
                  =c_(d,sigma)|eta|^sigma.

For f_delta(x,v)=exp(i xi_delta x_1), the free backward test is

    u_delta(t,x,v)=D_delta(T-t) exp(i psi_delta(t,x,v)),
    D_delta(h)=exp[-a0 c_(d,sigma) xi_delta^sigma
                                      h^(1+sigma)/(1+sigma)].

It satisfies (partial_t+v.grad_x+L_a0)u_delta=0 and
u_delta(T)=f_delta. Each fixed-delta test is bounded and smooth; its
generator identity can be localized in phase and then passed using
the bounded terminal value and finite integrated perturbation rate.
No first moment of the stable velocity is required for that passage.

Define

    J(u)=integral [1-cos(u z_1)]rho(z)|z|^(-d-sigma)dz,
    W(u)=theta(u) exp[-a0 c_(d,sigma)u^(1+sigma)/(1+sigma)]J(u),
    A_*=integral_0^1 W(u)du>0.                        (ETV4.1)

Positivity follows because rho has positive mass off z_1=0 and theta
is nonzero on a subinterval of (0,1). On the perturbed shell, changing
variables w=delta z and using xi_delta h delta=h/H_delta yields

    (L_(k_delta)-L_a0)u_delta
       =-epsilon delta^(-sigma)theta(h/H_delta)
             D_delta(h)J(h/H_delta)
                    cos(psi_delta)exp(i psi_delta).

Since cos(psi)exp(i psi)=(1+exp(2i psi))/2, actual-law Dynkin gives the
EXACT identity

    E_delta exp(i xi_delta e1.X_T^delta)
       -E_0 exp(i xi_delta e1.X_T^0)
      =-(epsilon/2) A_*
       -(epsilon/2) integral_0^1 W(u)
           E_delta exp(2i xi_delta
              e1.[X_(T-H_delta u)^delta
                                  +H_delta u V_(T-H_delta u)^delta])du.
                                                               (ETV4.2)

Here e1 is the first coordinate unit vector. No
first-order truncation or formal perturbation series has been used.

## ETV5. Uniform remainder and a nonvanishing terminal Fourier bias

For the free law, write t=T-h with 0<=h<=H_delta<T/2. Its relevant
linear phase is

    X_t^0+h V_t^0
       =X_0+T V_0+integral_0^t (T-s)dL_s.

Consequently, whatever the initial law,

    |E_0 exp(2i xi_delta e1.[X_t^0+h V_t^0])|
       <=exp[-a0 c_(d,sigma)(2xi_delta)^sigma
                 (T^(1+sigma)-h^(1+sigma))/(1+sigma)]
       <=b_delta,
    b_delta=exp(-c_T xi_delta^sigma)->0.              (ETV5.1)

The positive constant c_T can be fixed uniformly over the displayed
range of h. The coupling bound (ETV3.2) applied to this moving phase
test gives

    |E_delta exp(2i psi_delta(t,Z_t^delta))|
                                  <=b_delta+2epsilon B. (ETV5.2)

Fix epsilon<=min(a0/2,1/(8B)), strictly positive. For delta sufficiently
small, b_delta<=1/4. Taking real parts in (ETV4.2) then yields

    E_delta cos(xi_delta e1.X_T^delta)
        -E_0 cos(xi_delta e1.X_T^0)
       <=-(epsilon A_*/2)(1-b_delta-2epsilon B)
       <=-epsilon A_*/4.                             (ETV5.3)

The cosine is a bounded real spatial test, so (ETV1.2) follows with
c_*=A_*/4. The detectable frequency diverges as delta decreases; this
is fully consistent with the strong path coupling metric (ETV1.1).

## ETV6. What this does and does not exclude

FAS fixed-cutoff laws agree with a scalar kernel on marks above delta
and converge to scalar laws against fixed smooth tests as delta tends
to zero. The present construction proves that those facts, even with
smooth phases, a single finite perturbed shell, identical initial data,
and quantitative pathwise metric convergence, DO NOT imply uniform
terminal SPATIAL total-variation convergence. A proposed endpoint
total-variation replacement must use additional sharp-family structure.

This is not a counterexample to spatial density or a Holder estimate.
In dimension one its coefficient belongs to SCH's global one-frequency
Fourier class, which has an independently proved classical Holder
estimate. Nor is there an immutable spatial label or a two-anchor
sharp field in this construction.

The distinction between endpoint and spacetime occupation is crucial.
The coefficient burst occupies a time interval of length delta^sigma.
This proof does NOT show nonconvergence in total variation of the
spacetime spatial occupation, and does NOT refute a cutoff-uniform
occupation-overlap theorem. FAS/OLU's tag is an almost-every-time
occupation statement; its remaining communication question is still
open after this endpoint countertest.

No external theorem is used for the new construction beyond the
elementary stable characteristic function, finite Poisson marking,
and localized Dynkin identity explicitly instantiated above.
