# Reaction-weighted balanced births and their exact field work

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **RWB**, version 1.
Status: positive reaction-specific source and critical total-intensity
bound; independent audit requested. Native field/fine transfer is open.

This refines CBR's centered-reference physical source. Instead of paying
the terminal reaction by the bound m_k R/tau, it balances exactly the
reaction-weighted risk. Its total receiving-g birth intensity has the
critical bound C P/(tau z), even though the scalar source multiplier is
of order 1/tau. The conditional output selector and its full field-work
integral are retained. A separate conservative construction owns the
population-level uniform-color-death normalization.

## 1. Exact centered experiment and zero-color conventions

Use CBR v1, with h_out=1, zero Gaussian floor on each positive K floor,
the SAME physical q and the centered Student weight

    k(y)=<y>^(-m_k),   m_k=2d+2sigma+2,
    C_tau(y)=K_(A tau)(y)k(y)/z,
    m_tau=int C_tau(y)dy in [m_-,m_+],
    F=X+tau(V+Y),       dN_i=dM_i g(V)C_tau(Y)dY.

Write P_i=int g dM_i, P=P_0+P_1, p_i for the colored output densities,
p=p_0+p_1, and u=p_1/p where p>0. Elsewhere set u=0. Define

    chi(y)=-y.grad log k(y)=m_k |y|^2/(1+|y|^2),
    q_i(f)df=E_(N_i)[chi(Y)1_(F in df)],
    c_i(f)=q_i(f)/p_i(f) if p_i(f)>0, and c_i(f)=0 otherwise.
                                                               (RWB1)

Since 0<=q_i<=m_k p_i, the zero convention never discards a nonzero
numerator. In particular 0<=c_i<=m_k. Put

    a_post=p_0p_1/p, with value zero at p=0,
    r_0=u,   r_1=1-u,
    lambda(f)=u(f)c_0(f)+(1-u(f))c_1(f).                 (RWB2)

Thus 0<=lambda<=m_k. If either color density is zero, lambda=0 with
these conventions. The exact identity, including all zero-color cases,
is

    a_post(f)lambda(f)=q_0(f)u(f)^2+q_1(f)(1-u(f))^2.

Consequently the scalar reaction risk is

    T_chi:=E_N[chi(Y)|I-u(F)|^2]
          =int a_post(f)lambda(f)df.                    (RWB3)

The terminal reaction in CBR9 is exactly T_chi/tau.

## 2. Its total mass is critical before any posterior estimate

Integration by parts using div(yK_a)=sigma p_a gives

    int C_tau(y)chi(y)dy
                  =(sigma/z) int p_(A tau)(y)k(y)dy
                  =:sigma c_a/z,     0<c_a<=1.         (RWB4)

The outer boundary vanishes because k decays, and there is no inner
boundary at positive a. This uses the complete reference kernel and
all velocities. Since the centered reference increment is independent
of the parent before observation, RWB4 and chi<=m_k imply

    0<=T_chi<=min(m_k R, sigma c_a P/z)
                         <=min(m_k R, sigma P/z).       (RWB5)

This is a GLOBAL weighted-mass estimate. It is not a pointwise bound
c_i(f)<=C/z, and does not imply such a conditional statement.

## 3. Exact balanced physical source for T_chi

For any deterministic beta>=0, define the actual physical births

    B_i^chi(dx,dW)
      =beta int M_i(dx,dv) [g(v)/g(W)] C_tau(W-v)
             r_i(x+tau W)lambda(x+tau W)dW.             (RWB6)

The current population and its own posterior determine lambda. This
is a present-state source, not conditioning the continuation on a future
event. The later continuation remains the original q. The selected
receiving half and its whole even completion are those of CBR12; the
additional multiplier r_i lambda is bounded, and the scalar beta is
displayed rather than treated as an admissible bounded control.

The receiving-g weighted RAW focal output F_0=X+tau W has identical
color densities

    (g B_i^chi)(F_0 in df)=beta a_post(f)lambda(f)df,
                                                     i=0,1. (RWB7)

Each color therefore has weighted birth mass beta T_chi. A fresh
independent centered reference sample is common additive postprocessing,
so the two full source output densities are again identical:

    s_0^chi(f)=s_1^chi(f)
             =beta[C_tau^out*(a_post lambda)](f),
    C_tau^out(f)=tau^(-d)C_tau(f/tau).                    (RWB8)

The literal source loss against the SAME current u obeys

    S_chi=beta int[C_tau^out*(a_post lambda)](f)
                                  [u(f)^2+(1-u(f))^2]df,
    beta m_tau T_chi/2<=S_chi<=beta m_tau T_chi.          (RWB9)

No posterior has been refitted in this identity. In particular
beta=2/(m_tau tau) pays the entire positive terminal reaction
T_chi/tau in the complete CBR current, if this source is added without
a death term.

For either beta=2/(m_tau tau) or beta=4/(m_tau tau), the total weighted
birth intensity has the stronger structural bound

    sum_i int g dB_i^chi=2 beta T_chi
              <=C min(R/tau, P/(tau z)).                (RWB10)

This improves the unweighted-in-chi source clock CBR17. It does not
by itself bound descendants or transfer their native fine budget.

## 4. Exact interface to uniform per-color deaths

For the conservative construction, the corresponding per-color death
coefficient is

    delta_i=beta T_chi/P_i if P_i>0, and delta_i=0 otherwise.
                                                               (RWB11)

If either P_i=0 then R=T_chi=0, so the zero convention is consistent.
The total receiving-g weighted death intensity equals 2 beta T_chi,
the same as RWB10. Write R_i=int p_i r_i^2, so R_0+R_1=R. The exact
risk loss caused by these deaths is

    S_death=beta T_chi [R_0/P_0+R_1/P_1],               (RWB12)

with zero terms in the zero-color case. Thus the birth-minus-death
risk gain has the lower bound

    S_chi-S_death
      >=beta T_chi [m_tau/2-R_0/P_0-R_1/P_1].          (RWB13)

For example, if P_i>=kappa P with kappa>0 and
R/(m_tau P)<=kappa/4, then the bracket is at least m_tau/4.
The choice beta=4/(m_tau tau) then pays T_chi/tau. Under the same
color comparability, each delta_i is O(1/(tau z)); the total intensity
bound RWB10 does not require that extra hypothesis.

These are the precise source/death formulas to be used by the separate
population normalization theorem. This note does not silently impose
P_0=P_1 under a ground potential, omit its bounded correction, or assume
that the small-risk condition holds everywhere.

## 5. The complete conditional field-work term

Let H_i(t,x,v)>=0 be a SAME bit-value field, for example TGS's
whole-reward h_i or |B-i| for a fixed bounded native field B. Define
the ACTUAL conditional receiver values

    H_i^rec(f)=E_(N_i)[H_i(t,X,V+Y)|F=f],               (RWB14)

with zero convention on p_i=0. The exact birth work is

    W_birth(H)
       :=sum_i int g(W)H_i(t,x,W)B_i^chi(dx,dW)
        =beta int a_post(f)lambda(f)
                             [H_0^rec(f)+H_1^rec(f)]df. (RWB15)

Equivalently, before conditioning it is

    beta sum_i int M_i(dx,dv)g(v) int C_tau(y)
       r_i(x+tau(v+y))lambda(x+tau(v+y))
                                  H_i(t,x,v+y)dy.      (RWB16)

Let E_i(H)=int g(V)H_i(t,X,V)dM_i. With the deaths RWB11, the exact
NET field work is

    W_birth(H)-W_death(H)
      =beta {int a_post lambda(H_0^rec+H_1^rec)
                -T_chi[E_0(H)/P_0+E_1(H)/P_1]}.        (RWB17)

This conditional term has no sign asserted here. The current source
selector cannot be pulled out of a centered physical increment.
The explicit sender/receiver decomposition is

    W_birth(H)=beta sum_i int g(V)H_i(t,X,V)
          [int C_tau(y)r_i(F)lambda(F)dy]dM_i
       +beta sum_i int g(V) int C_tau(y)r_i(F)lambda(F)
                        [H_i(t,X,V+y)-H_i(t,X,V)]dy dM_i. (RWB18)

The second line is a selected increment. Evenness of C_tau does not
make its coefficient r_i(F)lambda(F) even in y. No absolute-curvature
bound with a free 1/z gain is inferred for that line.

One valid upper bound, retaining only the established native receiving
input, uses 0<=r_i lambda<=m_k and CBR14:

    W_birth(h)<=C beta int g(V)[h_I(t,X,V)+K(t,X,V)/z]dM_t. (RWB19)

For the ORIGINAL population this gives fixed-prefix native-vanishing
work, with the same scale losses already displayed in CBR23. RWB4's
unweighted mean chi of order 1/z does NOT upgrade RWB19 to O(d_j/z):
the posterior selector and H_i^rec can correlate with chi at a common
output. For the TOTAL feedback population even the original work
budget on the right must be proved afresh.

## 6. Remaining native obligation

The exact reaction can now be canceled by a balanced physical source
whose total weighted intensity is at most C P/(tau z), and the
uniform-color death interface retains the net small-risk gain.
The unresolved quantity is the conditional work RWB15--18 and the
actual sharp-decoder fine budget of the resulting horizon-dependent
physical family. Neither the critical total intensity nor bounded
total weighted mass supplies that budget. All source, death and
ground-normalization terms must be retained in any proposed closure.

Exact dependencies:

- CBR v1, `814078e9ba9d8ed1943d40ed4591b8f03121b960`.
- RKR v1, `bab46f6afa2c623590d1bcb012530cd2bbad71a4`.
- TGS v1, `68af9ef1ce1eaaeb3cc2671706463ecf7b1463e5`.
- BCF v1, `80a67b048a902066f9b93f709791dbce9afd14cf`.

Provenance: this author derived the conditional reaction selector and
its complete mean-mass identity. Repo_setup proposed uniform per-color
deaths; root specified the conservative choice beta=4/(m_tau tau) and
the need to retain the exact conditional field-work term. The full
conservative population theorem is owned by repo_setup's separate note.
