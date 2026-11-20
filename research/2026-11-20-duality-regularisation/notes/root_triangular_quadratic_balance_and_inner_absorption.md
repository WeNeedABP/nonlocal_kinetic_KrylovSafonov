# The triangular quadratic balance with both inner flux errors absorbed

Date: 20 November 2026. Author: /root.
Identifier: **TQB34**.
Status: exact original-law auxiliary balance and a finite-age reduction to the genuine positive residual tail and physical source/faces. The unrestricted target remains open.

## 1. Exact sources and what is new in this combination

The triangular positive transport construction is PRIOR work:
TAF32 **88b7ad126f2be716c60122ff614419979e816454**, independently audited at **f7a2ff384254a0f0475d4c94d696d9bc7307c863**. Both were read completely. HAT32 **f2d483239ee24e3190f64f56c58f0141c39221b7** and the same-mark countercalibration SDC32 **9ab2a97e66c085f902114421c4dadaad978c4773** were also read completely. No new commutator or generic coefficient-square absorption is claimed.

The present combination uses the new relative dyadic extension TDP34 **301a78ee51cf9631920dd14fe1927989dab99e2d**, the weighted colour identity and inner estimates DPW34 **e9ccd673002837de9caf36ebe45a80c6c05b9b62** (audit **ef25e423d217ce1a8a68e7011c2af1602a74a90f**), and the finite positive flux SFG34 **e2ee7ca3bf540b79bc180e7ff3d541058da119d3**. These arguments are read in full, not inferred from index summaries.

The result below avoids the generic same-mark coefficient square which SDC disproved. It instead controls the complete small-flux signed covariance through the actual colour derivative budget. The finite physical tail is still present.

## 2. One physical law and one inherited triangular observer

Let mu_0(t),mu_1(t) be two actual passive positive finite forward populations with the SAME original increment-even row k_(t,z)(w), lambda<=k<=Lambda. Retain all actual source and removal distributions S_i:

    T mu_i=L_k^*mu_i+S_i,
    T=partial_t+v.grad_x.                          (TQB1)

For an elementary full-space proof one may first take finite positive-age cutoffs, smooth data, and a bounded physical velocity support, with all displayed currents integrable. The actual stopped-law application retains its receiving exit/source measure. More general distributions require the corresponding limits and boundary currents; they are not presumed to vanish.

Use the convention

    nu(dw)=|w|^(-d-sigma)dw,
    D_r w=(-r w,w),
    S_r phi=(1/2)int delta_(D_r w)^2 phi nu(dw).

Reserve lambda_0=lambda/2 of the ORIGINAL stable row, choose b=lambda_0/2, and apply SFG only to the residual k-lambda_0. Its lower bound is lambda/2. Let

    Jcal_h=b int_0^h(1-r/h) S_r dr,
    K_h=exp(Jcal_h),
    Acal_h=b int_0^h(r/h^2)S_r dr,
    Ccal_h=(b/h)int_0^h S_r dr.                    (TQB2)

Here K_h denotes the independent probability convolution. TAF gives

    partial_h K_h=Acal_h K_h,
    [v.grad_x,K_h*]=(-b S_0+Ccal_h)K_h*,
    Ccal_h-Acal_h=Jcal_h/h.                       (TQB3)

TDP supplies its relative derivatives, genuine dyadic increments and full-tail translation bounds. In particular S_r K_h has an L1 representative of size C/h for 0<=r<=h, including sigma<=1. No first moment of the observer noise is used to justify TQB3.

## 3. Exact flowed populations and the changing physical split

At every fixed h set R(h)=varrho h^(1/sigma). Use SFG with a fixed structural soft exponent L>d+sigma/2+2. Write F_(i,R) for the positive residual small-flux matrix, rho_(i,R)=J_R*_v mu_i, and L_(tail,R) for the genuine positive residual finite-rate generator. Then

    L_(k-lambda0)^*mu_i
       =(1/2)div_v div_v F_(i,R)+L_(tail,R)^*mu_i.

Define

    a_i=K_h*mu_i,       a=a_0+a_1,       pi=a_1/a,
    m_i=Psi_R*_v a_i,   m=m_0+m_1,       theta=m_1/m,
    B_i=K_h*F_(i,R),    B=B_0+B_1,
    tau_i=K_h*[L_(tail,R)^*mu_i],
    s_i=K_h*S_i.                                    (TQB4)

Combining the exact physical equation with TQB3 yields

    (T-partial_h)a_i
      =(lambda_0-b)S_0 a_i+(1/h)Jcal_h a_i
          +(1/2)div_v div_v B_i+tau_i+s_i.         (TQB5)

The radius changes with h, but NO radius-profile derivative is missing from TQB5: the derivative on its left acts only on K_h*mu_i, which contains no R. The physical generator is decomposed at each h as an algebraic identity. A different functional which itself contains B_i, rho_i, a coefficient label or its R-dependent weight WOULD have a real profile derivative. This distinction is essential.

For varrho below the structural threshold, TDP gives m comparable to a and 0<=B_i<=C Z_R m_i I, with Z_R proportional to R^(2-sigma).

## 4. The full quadratic colour identity

Write

    M(t,h)=int a pi(1-pi),
    T_0=pi^2,       T_1=(1-pi)^2.

For any symmetric common Levy generator Q define its nonnegative quadratic colour action

    A_Q(t,h)=int a(y)int |pi(y+e)-pi(y)|^2 nu_Q(de)dy. (TQB6)

For Q=S_0 write A_0. These are tangent actions at the SAME receiving populations. The exact identity for a common translation channel follows by expanding the two classifier squares; it needs no equal colour-conditioned source posterior.

Set

    R_pot=B_1-theta B,
    E_in(t,h)=int [R_pot+(theta-pi)B]:D_v^2 pi,
    Tail(t,h)=sum_i int T_i tau_i,
    Source(t,h)=sum_i int T_i s_i.

Direct differentiation, integration by parts and the perspective identity give

    (partial_t-partial_h)M
      =(lambda_0-b)A_0+(1/h)A_(Jcal_h)
         +int B:(grad_v pi tensor grad_v pi)
         -E_in+Tail+Source.                       (TQB7)

The two pieces of E_in are exactly TCM's two-carrier terms. Neither is erased by identifying a with m. Both common actions and the finite matrix-gradient term are nonnegative. Tail is a signed TESTED action of a positive physical kernel; positivity of that kernel does not make Tail nonnegative after a phase observation.

## 5. All rectangle faces, before any estimate

Fix 0<e<H, 0<T<infinity, delta>0 and a nonnegative C1 physical-time weight psi. Put w(h)=(H/h)^delta and

    Coarse=int_0^T psi(t)M(t,H)dt,
    Fine=w(e)int_0^T psi(t)M(t,e)dt,
    Bulk=int_0^T int_e^H psi w M dh dt/h,
    Initial=psi(0)int_e^H w M(0,h)dh,
    Terminal=psi(T)int_e^H w M(T,h)dh.

Integrating TQB7 gives the exact equality

    Coarse+delta Bulk+Initial
      +(lambda_0-b)int int psi w A_0
      +int int psi w A_(Jcal_h)/h
      +int int psi w B:(grad_v pi tensor grad_v pi)
    =Fine+Terminal-int int psi'(t)w M
      +int int psi w E_in
      -int int psi w Tail-int int psi w Source.    (TQB8)

All double integrals are over [0,T]x[e,H] with dh dt. A cutoff formulation has its exact transport/nonlocal cutoff currents in Source or separately on the same side. In particular a physical terminal face or time-cutoff term cannot be dropped just because the auxiliary fine face is small.

## 6. Absorb BOTH inner errors on this same rectangle

At each fixed physical time the prior is fixed during the h comparison, so TDP and DPW apply exactly. Allocating actual fractions of lambda_0-b to the common vertical action, and a fraction of delta Bulk to the first DPW Young term, gives

    int int psi w |E_in|
      <=(lambda_0-b)/2 int int psi w A_0
          +(1/4)delta Bulk
          +C[varrho^(4-2sigma)/delta+varrho^(4-sigma)]
                                            [Coarse+delta Bulk]. (TQB9)

Constants include the fixed structural allocation choices. Hence there is a structural c>0 such that choosing

    0<varrho<=varrho_*,
    varrho^(4-2sigma)<=c delta,
    varrho^(4-sigma)<=c                            (TQB10)

absorbs the last term. For example, after decreasing c, one obtains

    (1/2)Coarse+(1/2)delta Bulk+Initial
      +(lambda_0-b)/2 int int psi w A_0
      +int int psi w A_(Jcal_h)/h
      +int int psi w B:(grad_v pi tensor grad_v pi)
    <=Fine+Terminal-int int psi' w M
       -int int psi w Tail-int int psi w Source.   (TQB11)

This is a concrete finite-age estimate with the true residual row. It closes the two finite-flux inner covariance errors, retains a genuine own-observer amplitude action, and needs no derivative of the moving flux profile. It is conditional only on the declared original forward equation and the usual explicit integrability/cutoff passage, not on a generic adjoint density estimate.

## 7. The exact remaining obligation

The original residual tail has rate C varrho^(-sigma)/h. Its signed tested action in TQB11 is the principal unclosed interior term. A bare finite-rate loss bound, or UFT's uncoloured density-power bound, is critical at h=0. Earlier small-binary-degree tail estimates do not use the native inverse-height p and cannot inherit its favorable FFD parameter separation.

The new quadratic fine face QFF34 **949ea65754b77b3dd9e5481fa1a77b6ed45585e1** tends to zero on its declared native diagonal. It does not automatically settle Initial, Terminal, the physical-time weight, source or exits. These must be treated on this SAME triangular-observer experiment. Nor does a positive own-amplitude action pay a generic same-mark coefficient square: SDC's explicit divergence still applies.

The next executable action is to keep the signed Tail expression in TQB7, its actual source-coefficient covariance and the positive amplitude action together, rather than replace it by the countercalibrated generic coefficient square. A separate native source identity or lawful relative potential is still needed for a complete target proof.

