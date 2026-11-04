# Independent reconstruction of the growing proxy's actual current defect

Date: 2026-11-04. Auditor: `/root`.

Audited source: `counter_growing_proxy_weighted_current_defect.md` (GMD),
exact Git blob `226e2a07f203401abaa247d631eef43a839a018e`.
The full argument was read. The final change from its preceding frozen
version only updates the GAF provenance to its final source. The root
also read the complete GAF argument and the complete inherited GWT
source; GCD and its independent reconstruction were checked previously
in this window.

Verdict: **NO_GAP_FOUND within the stated one-dimensional, own-TSC-law
scope.** This is a distributional error-current estimate. It is not a
Lebesgue derivative estimate or a bound on complete crossings.

## 1. The extra velocity factor is paid explicitly

Put q=1+sigma, a_R(v)=(1+|v|/R)^(-q), and
w_R(v)=(1+v^2/R^2)^(-m). The condition 2m>=2+sigma gives

    w_R<=C a_R,       |v|w_R<=C R a_R,
    |v|^2 w_R<=C R^2.

The second inequality follows at infinity from the exponent
1+q-2m<=0, and all three ratios are bounded near the origin. Thus the
existing natural-weight receiver fidelity pays the ACTUAL error flux
without a Cauchy--Schwarz loss. The receiver's own centered velocity
moment is a different quantity and is not substituted for that flux.

## 2. The source is the inherited absolute source

For the actual tagged measures mu_i and j_i weighted by w_R, the
Dynkin formula gives partial_t mu_i+partial_x j_i=s_i. The stable
upper bound and

    |delta_z^2 w_R(v)|<=C min(|z|^2/R^2,1)

give sum_i ||s_i||<=C_T R^(-sigma). This is uniform in the source
velocity and in the actual admissible row. It is an ABSOLUTE bound;
no false relative estimate with a factor w_R(v) is used. The note
correctly attributes this continuity equation and its true source to
GWT rather than presenting them as a new theorem.

The currents are finite on the fixed interval because |v|w_R(v)<=CR.
No first moment of the unweighted stable velocity is required.

## 3. Continuous profiles suffice for the displayed distribution

On a fixed compact time-space rectangle, write F_R for the raw broad
average and m_R for its clipped version. The actual range envelope
gives |F_R-m_R|<=omega_(alpha,R), with

    omega_(alpha,R)=C alpha[1+log(2+R)](2+R)^alpha.

Natural-weight fidelity and the two weight comparisons therefore give

    sum_i ||(F_R-i)mu_i||<=C[alpha R^sigma+omega_(alpha,R)],
    sum_i ||(F_R-i)j_i||<=CR[alpha R^sigma+omega_(alpha,R)].

Every product is well defined because F_R is continuous and locally
bounded. Define the distribution D_i F_R by

    D_i F_R=partial_t(F_R mu_i)+partial_x(F_R j_i)-F_R s_i.

Subtracting the constant i and using the exact continuity equation
gives

    D_i F_R=partial_t[(F_R-i)mu_i]
              +partial_x[(F_R-i)j_i]-(F_R-i)s_i.

This is an identity between distributions. It neither evaluates a
Lebesgue derivative of F_R on a singular measure nor invokes a
chain rule there. Pairing with a compactly supported C1 test gives
exactly the three terms in GMD8. Compact support removes the time
faces honestly; arbitrary tests would restore those faces.

## 4. The optimized scale has the claimed power

For R=alpha^(-1/(1+2sigma)), equivalently alpha=R^(-1-2sigma),

    alpha R^sigma=R^(-1-sigma),
    R omega_(alpha,R)=O(R^(-2sigma)log(2+R))
                     =o(R^(-sigma)).

Here (2+R)^alpha stays bounded and tends to one. Since sigma>0,
R^(-sigma)log R tends to zero. The absolute source term is already
O(R^(-sigma)). The stated C1-dual distributional norm bound follows.

## 5. What the estimate leaves open

For a C1 profile the distribution equals F_t mu_i+F_x j_i. For the
continuous sharp field no such identification is claimed. Even in a
classical situation, substituting F_t+J_x=A leaves

    A mu_i - J_x mu_i + F_x j_i.

The available bound on the continuous product J mu_i does not bound
J_x mu_i. Integrating by parts would create a derivative of the
rough source measure. The actual current j_i also need not equal
the independently averaged receiver moment J times mu_i. Both
distinctions are explicitly retained. Consequently this result
quantifies a vanishing remainder at the existing source/current gate
but does not supply GCD's required crossing upper bound.

The unrestricted target remains unresolved. The estimate uses the
same actual TSC population throughout and makes no transfer of its
curvature or receiving budgets to the original MRP law or a new
common-feedback law.
