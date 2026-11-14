# Discounted logarithmic future costs with their true terminal atom

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **FQD**, version 1.
Status: positive common-field construction and exact signed complete
square identity. The original RKR receiver reaction remains OPEN.
Independent audit requested.

This tests a genuinely different age choice after FQI's sharp sliding
window. Sampling a future logarithmic age with hazard p/s removes the
moving sharp edge. Its actual terminal atom remains in the field and
in every error estimate. The full critical physical work becomes small
with p, but the certified common-focal receiver separation also becomes
of order p. No cancellation of that geometric cost is asserted.

## 1. An actual future sample on the original natural law

Keep FCF's same original natural generator Q, immutable bit I, complete
costs b_i^T, and centered reference mass m_z. Thus, pointwise,

    c_i=b_i/m_z in [0,2],  C=c_0+c_1 in [1,4],
    0<=C-1<=2c_i  for BOTH i.                         (FQD1)

Fix 0<p<=1 and finite prefixes z_min<=z<=M<N. All parameters, including
the positive floor exp(-N), are fixed before the native limit. Let
t_s=T-tau_*exp(-s). Independently of the original Q path, sample an age
S with density p z^p s^(-p-1) on [z,N) and mass (z/N)^p at N. Define

    k_i^p(T,t,Z)
       =E^Q_(t,Z)[int_z^N p z^p s^(-p-1)c_i^T(t_s,Z_(t_s))ds
                   +(z/N)^p c_i^T(t_N,Z_(t_N))].     (FQD2)

The weights add exactly to one. The last term is the TRUE terminal
atom; it is not omitted or replaced by a nonexistent infinite-time
boundary. This is a future field on the ORIGINAL law, not a future
observation population or a feedback choice of the original q.

The physical hazard is kappa=p/(tau z). The exact extended-generator
equation, with its actual terminal data k_i^p(t_N)=c_i^T(t_N), is

    D_Q k_i^p=kappa(k_i^p-c_i).                      (FQD3)

For bounded Borel costs, this follows directly from the time-inhomogeneous
Markov resolvent identity. It can equivalently be derived with bounded
smooth costs and finite mark cutoffs before the established passage.
No derivative of the sharp decoder or of the coefficient row is used.

Put S_p=k_0^p+k_1^p, E_p=S_p-1, and F_p=k_0^p/S_p. Positivity gives

    1<=S_p<=4,  0<=E_p<=3,
    E_p<=2k_i^p,  |F_p-i|<=k_i^p  for both bits.      (FQD4)

The exact original-Q identities are

    D_Q E_p=kappa[E_p-(C-1)],
    D_Q F_p=R_p-Gamma_Q(E_p,F_p)/(1+E_p),
    R_p=kappa(F_p C-c_0)/S_p.                        (FQD5)

The denominator commutator is retained on Q; no Q^(S_p) law is
declared native. For either actual bit,

    |F_p C-c_0|<=C|F_p-I|+c_I.                      (FQD6)

One may also sample FCF's complementary spatial phi_s with the SAME
distribution including its terminal atom. Its common field U_p obeys
D_QU_p=kappa(U_p-phi_z) and |U_p-I|<=k_I^p. The geometric receiver
lower bound below is for the literal cost ratio F_p, which retains
the displacement part of the complete cost.

## 2. Positive Fubini and the cost of the terminal atom

Let A_alpha(s) denote the original horizon-averaged complete cost from
FCF, with int_(z_min)^N A_alpha(s)ds<=C. Since m_s is bounded above and
below, the same bound holds for c_I. The original population mu_i=gM_i
evolves under Q plus the bounded potential c_g; its finite physical
horizon comparison is structural. Therefore

    B_p(z):=int_J sum_i int k_i^p(T,T-tau,Z)dmu_i(T-tau)
       <=C p z^p int_z^N A_alpha(s)s^(-p-1)ds
                         +C(z/N)^p A_alpha(N).       (FQD7)

Actual time-domain indicators and native finite-index residuals are
retained as in FCF. No common-field horizon factorization is used.
The bounded total mass and 0<=c_i<=2 give A_alpha(N)<=C. This elementary
bound suffices, so no unproved pointwise trace of the fine budget at N
is needed. Define

    epsilon_(p,M,N)=M(M/N)^p.                         (FQD8)

Positive Fubini gives

    int_(z_min)^M B_p(z)dz <=C[p+epsilon_(p,M,N)],
    z B_p(z)<=C[p+z(z/N)^p],  z<=M.                 (FQD9)

Indeed integrating z^p on z<=min(M,s) supplies p/(p+1), while the
true terminal atom contributes at most
A_alpha(N) M^(p+1)/((p+1)N^p). A sharper justified terminal trace may
improve this term, but is unnecessary here. For fixed p and M, choose
N sufficiently large, still within N<=c_*/alpha, to make epsilon as
small as desired; then make the native passage at those fixed values.
There is no simultaneous disappearance of the terminal atom by fiat.

Consequently the own-bit values of U_p,F_p and the nonnegative field
E_p have integrated fine error C[p+epsilon], and their weighted endpoint
errors z int|field-I| are bounded by the same quantity. In particular
the coarse error is O(p/z_min)+(z_min/N)^p, with its actual coefficient
retained; this statement does not presume an arbitrarily movable
positive coarse-risk face.

## 3. Small complete work in the critical physical weight

On the original source-free observation domain O_M after t_0,

    int_(O_M) z int (|D_QF_p|+Gamma_QF_p)dmu dt dT
                         <=C[p+epsilon_(p,M,N)].     (FQD10)

The same estimate holds for U_p and for E_p with its corresponding
nonnegative value bound. Here dt=tau dz and Gamma includes ALL physical
marks. The factor z is part of the estimate; this is stronger than a
claim about an unweighted time integral but is not a bound for the
singular receiver trace Gamma/(tau z).

For completeness, z kappa dt=p dz. FQD5--7 give

    int_(O_M) z|D_QE_p|dmu dt dT<=C p[1+p+epsilon],
    int_(O_M) z|R_p|dmu dt dT<=C p[1+p+epsilon].     (FQD11)

Apply the ORIGINAL-law square identity to E_p^2. Its weighted endpoints
are paid by E_p^2<=3E_p and FQD9. In

    d int z E_p^2 dmu/dt
       =int [z(2E_p D_QE_p+Gamma_QE_p)
                        +z' E_p^2+z c_g E_p^2]dmu,

the z'=1/tau term has a favorable negative sign when solving for the
nonnegative square integral. The bounded potential costs at most
C int z tau E_p dz, hence C[p+epsilon], since z tau is bounded on the
fixed physical horizon. Thus int z Gamma_QE_p<=C[p+epsilon].

Next apply the same identity to (F_p-I)^2. The complete mixed bracket
in FQD5 satisfies pointwise

    |2(F_p-I)Gamma_Q(E_p,F_p)/(1+E_p)|
           <=(1/2)Gamma_QF_p+C Gamma_QE_p.

Its absorption proves the square part of FQD10. Weighted integral
Cauchy--Schwarz for the same mixed bracket gives the generator part.
This derivation keeps the actual triangular (T,t) domain; F_p depends
on T and has not been factored out of the horizon integral.

The true source/coarse and terminal faces have not been discarded.
The only source-free restriction is the original continuation after
t_0 already used in FCF. If additional births are present, their exact
value terms must be appended before using FQD10.

## 4. A signed coupled identity without a denominator Young loss

Set Psi_p=k_0^p k_1^p/S_p. FQI's homogeneous concave identity gives

    D_QPsi_p
       =kappa[Psi_p-L_p]-D_p,
    L_p=(1-F_p)^2 c_0+F_p^2 c_1,
    D_p=int Q(w)S_p(v+w)[Delta_w F_p]^2 nu(dw).       (FQD12)

In particular D_p is comparable to the ORIGINAL full Gamma_QF_p.
The equation retains both the normalization/reproduction term
+kappa Psi_p and the negative current fine cost. It uses no sign of a
coefficient covariance. Since Psi_p<=k_I^p and
L_p<=c_I+4|F_p-I|, the actual critical integrals satisfy

    int z kappa Psi_p dmu dt dT<=C p[p+epsilon],
    int z kappa L_p dmu dt dT<=C p[1+p+epsilon],
    int z D_p dmu dt dT<=C[p+epsilon].               (FQD13)

These are additive bounds for this field's ORIGINAL physical generator.
They have not yet become bounds for RKR's reference-dilation reaction.

## 5. The receiver geometry spends the same small factor p

Fix 1<a<b with c_sep b<1+1/sigma, as in PCL, and take bz<=N. For the
native c_sep=1/4 one may use a=2,b=3. At any opposite-bit pair of
receivers with a common raw focal point x_i+tau w_i=f, PCL's full-tail
path event gives a uniform lower bound for the sum of the two expected
complete costs at each future age s in [az,bz]. The original Q versus
bounded Feynman--Kac comparison is structural. Integrating only that
part of FQD2 therefore yields

    k_0^p(t,x_0,w_0)+k_1^p(t,x_1,w_1)
          >=c(a^(-p)-b^(-p))>=c_(a,b) p,
    F_p(t,x_0,w_0)+1-F_p(t,x_1,w_1)>=c_(a,b) p.     (FQD14)

The last inequality uses S_p<=4. The probability assigned to the
certified PCL band is exactly a^(-p)-b^(-p), of order p as p decreases
to zero. The generic geometry proved here supplies no lower bound
independent of p. It is not claimed that every possible pair has an
upper gap O(p); only this available uniform lower bound has that scale.

To display the loss explicitly, use the zero-extra-Gaussian balanced
IRA pair so the receiver focal points agree. Write

    A_p(T,t)=int |F_p-I|dmu,
    G_p(T,t)=int Gamma_QF_p dmu.

The same exact pair marginals and RFS full-tail square estimate as in
FCF give

    c p R(T,z)<=C A_p(T,t)+C sqrt(R(T,z)G_p(T,t)/z),
    R(T,z)<=C p^(-1) A_p(T,t)+C p^(-2) G_p(T,t)/z.  (FQD15)

The first term has an integrated fine bound C[1+epsilon/p], not o(1).
The second asks for int Gamma/(tau z) dt, whereas FQD10 provides
int z Gamma dt. At a fixed short prefix its crude consequence has
a loss C_M[p+epsilon]/p^2, hence of order C_M/p when epsilon<=p.
Sending p to zero worsens this particular square/division argument.

Likewise, multiplying FQD12 by 1/p to expose a structural geometric
gap turns its order-p critical work into a fixed order-one budget.
The coarse potential correction is then of order 1/z_min, rather
than a native-vanishing perturbation of a fixed positive coarse face.
Neither observation is a no-go theorem for a better signed coupling.
They identify the exact small factor that such a coupling must avoid
spending twice.

## 6. The remaining original-current obligation

FQI's sliding edge and FQD's true terminal-atom construction both give
honest complete signed ledgers. A fixed additive budget for a field
generator alone does not prove the coefficient-one RKR comparison:
one still must express the ACTUAL signed terminal-ground reaction in
terms of that ledger with the correct parent/receiver transport,
collision, coarse, and source terms. RHP can pay compensated K drifts
by the original square work, but it does not identify an instantaneous
receiver T_W field derivative with the original sender D_Q field.

The reaction replacement at a fixed short floor can still use FCF/RFS
with its actual losses. No estimate of a T-dependent field is silently
promoted to the fixed-field horizon factorization. A complete solution
would need a signed identity preserving the favorable coupled square
while removing this receiver trace, or another independently proved
native comparison. No such cancellation is proved in FQD.

Exact dependencies: FCF `a7308ded19b71a92defa07da448a2016c910e3e8`;
FQI `b570444daa55b2a21c67dd04c8352c2f208379bd`;
PCL `220cbeaefadbd7f3d512ba72298355b5877ae06d`;
RFS `1750efea8807ec9b854825811418703fdaf4d52e`;
RHP `c20cfd466465cf2bb12bb6f939a0df2a41602ab0`.

Provenance: the logarithmic hazard and true-atom construction were
derived here after /root's sliding-window test. /root independently
flagged the order-p PCL band mass and requested its exact calculation.
This note records positive scoped estimates and the remaining signed
gate, not a resolution of the authoritative target.
