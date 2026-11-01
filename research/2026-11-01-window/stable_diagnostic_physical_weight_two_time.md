# Physical weights in the moving-future-clock entropy balance

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: exact finite-clock identities and source-observation inequality;
independent audit requested. No strict physical-current closure is proved.

Use REG's convex function `psi(r)=(1+r)log(1+r)-r`. Throughout,
physical current time is s and the independent auxiliary terminal
observation time is t>s. Unlike the inherited fixed-terminal method,
the old/recent weights are the PHYSICAL `G_s,Z_h(s)`.

## PWT1. A source-observation inequality with arbitrarily small entropy debit

Let `(m,n)` be a finite positive pair with bounded ratio `r=n/m`,
and let `S=a m` with `0<=a<=C_0`. Apply any common probability
observation kernel to obtain `(m_Y,n_Y,S_Y)` and posterior ratio
`r_Y=E_m[r(X)|Y]`. Define its psi entropy loss

    L=F_psi(m,n)-F_psi(m_Y,n_Y)
      =E_m D_psi(r(X)||r_Y(Y)).                        (PWT1)

For every epsilon>0,

    integral S_Y log(1+r_Y)
       <=integral S log(1+r)
                         +epsilon C_0 L+c_epsilon mass(S),      (PWT2)

where

    c_epsilon=(1+epsilon)log(1+1/epsilon)-1.

Proof: for `z=(1+v)/(1+u)>=1`,

    D_psi(u||v)=(1+u)(z-1-log z)>=z-1-log z,
    log z<=epsilon(z-1-log z)+c_epsilon.

The last constant is the exact maximum, attained at `z=1+1/epsilon`.
For z<1 the desired upper bound is immediate. Multiply by the actual
source density a and use a<=C_0. The conditional-mean identity makes
the mean Bregman term exactly L. No source regularity or prior density
is needed; zero ratios cause no singularity for psi.

In the research setting the INPUT pair is first observed only through
the fixed rational velocity kernel. RDG gives `S_R<=C_R 1_E m_R`,
so its input source logarithm is small by REG9. Any spatial Gaussian
blur and future Gaussian covariance form the subsequent common
observation in PWT2. Thus smearing the carrier costs an arbitrarily
small multiple of that SAME entropy loss plus a mass constant,
uniformly in the spatial blur. It does not cost an uncontrolled
`log(1/h)` merely because the carrier was hidden by observation.

## PWT2. The physical-weight observed pair

Use a finite-activity directional non-A clock first. At current s,
the physical history and its physical weights are independent of
the future clock configuration omega in `(s,t]`. Given omega, add
an independent Gaussian with covariance

    Sigma(s,t;omega)
      =theta sum_(s<r_j<=t)q_j L_(r_j-s,theta_j)
                                  L_(r_j-s,theta_j)^T,
    L_(u,theta)=(-u theta,theta),

and also an independent spatial Gaussian of positive covariance
and the fixed CURRENT-velocity rational observation. Let `M(s,t;omega)`
be the physical old/recent pair after that observation, and put

    F(s,t)=E_omega F_psi(M(s,t;omega)).

The old/recent terminal Doob weights are not used. Therefore an
impending non-A q atom does not change the incoming physical
weights or introduce a q-dependent future-birth remainder.

## PWT3. Continuous physical evolution and current-clock deletion

Let `B(x,v)=(v,0)` be the free-transport matrix. Between clock atoms,

    partial_s Sigma=B Sigma+Sigma B^T.

The spatial-only base Gaussian has zero commutator with B. Thus
physical free transport of the state plus this covariance evolution
transports the combined Gaussian observation by the same free flow.
Their Gaussian transport commutators cancel exactly. The fixed
rational velocity observation is the remaining transport current,
precisely `P_R,psi(s,t)` with gradient `grad_x log(1+r)`.

At an impending current-time `(theta_j,q)` atom, let M0 be the
incoming observed pair with that atom absent from the future
covariance. Its ACTUAL incoming q pair is exactly

    M_q^-=G_(theta q)^((0,theta_j)) M0.

The outgoing M_q^+ uses the actual bounded-tilt physical endpoint
law, and the same predictable physical old/recent weights.
MFC's survival/deletion identity gives

    DH(M0)[M_q^+-M_q^-]-B_H(M_q^-||M0)
       =DH(M0)[M_q^+-M0]
                                  +J_heat,v(q)-B_heat,v(q)
       =J_state(q)+L_heat,v(q).                        (PWT3)

Both terms refer to the same actual no-event pair. No Bregman
coercivity may be counted a second time after this exact cancellation.
The state term is the physical predictable-weight jump increment
tested at the observed entropy derivatives. Under the inherited
upper-q range, rational velocity derivative/moderation estimates
give its usual summable O(q) bound.

## PWT4. The full s and t derivatives, with source and death kept separate

Let C_state denote the actual state/collision terms, including the
finite A state operator and the non-A J_state sum. The A weight
increments are separate receiving sources: they are not hidden in
the state term. At fixed t the exact finite-clock identity is

    partial_s F
      =P_R,psi+C_state+L_v
       +(1/h)E_omega integral S_tr,obs log(1+r)
       -(1/h)E_omega integral n_obs log(1+r)
       +E_omega integral S_all,obs[log(1+r)-r].          (PWT4)

The last term is nonpositive. Define

    D_death(s,t)=E_omega integral n_obs log(1+r)
       =F(s,t)+E_omega integral m_obs[r-log(1+r)]>=F(s,t).

At fixed current s, increasing terminal t changes only the future
observation. A terminal-added non-A event changes no physical
s-weight or state. Hence its pair is exact common heat in the
oblique direction `L_(t-s,theta_j)`, and

    partial_t F(s,t)=-L_tilt(s,t).                     (PWT5)

There is NO terminal source/death or Doob-weight derivative in PWT5.
All physical birth/death terms occur explicitly in PWT4. The
current-v and terminal-tilted losses are different functionals of
the appropriate observed actual pair and cannot be identified.

For a fixed lag l, along `(s,t)=(s,s+l)`, solving PWT4--5 for the
current gives

    P_R,psi(s,s+l)
      =d_s F(s,s+l)-C_state+D_death(s,s+l)/h
       -B_source,obs(s,s+l)/h-O_source,obs(s,s+l)
       +L_tilt(s,s+l)-L_v(s,s+l).                      (PWT6)

Here O_source is the displayed nonpositive whole-source contribution;
its negative has the corresponding sign when solving for P. No
source sign is dropped in this exact formula.

Under the same finite-A/rational moderation used in RDG, the whole
receiving source obeys `S_all,obs<=C_R m_obs`, preserved by the
future Gaussian observation. Hence
`|O_source,obs|<=C_R mass(n_obs)`. Also
`0<=D_death-F<=mass(n_obs)`. These are mass debts, so solving for
the current keeps the entropy coefficient exactly one plus an
explicit `O(1/h)` term when recent mass is bounded. They do not
supply a strict entropy coefficient.

## PWT5. What PWT2 pays, and what it does not

Apply PWT2 separately at each physical s and future clock, using
the rational-only physical pair as input. It gives

    B_source,obs(s,t)
      <=B_source,input(s)
         +epsilon C_R[F_input(s)-F(s,t)]
         +c_epsilon mass(S_tr(s)),                    (PWT7)

after averaging the clock. The old input entropy is independent
of that future label; the observation may depend on it. Thus
physical sources can be estimated without a q-dependent future
source value. This is a concrete advantage over terminal weights.
Here F_input means the rational-only exact-base entropy. It need
not equal F(s,s) when the fixed positive spatial base blur is present.

Nevertheless PWT6 still contains the exact death term and the
difference `L_tilt-L_v`. As l tends to zero at fixed positive blur,
one recovers the original physical entropy balance. The coefficient
of the discounted entropy is still one; PWT7 alone does not turn
it into a strict contraction.

There is also an exact warning for exponential lag averaging. If
the observation family is defined for all l>=0 and its entropy
has the usual bounded-endpoint integrability, set

    F_exp(s)=integral_0^infinity exp(-l/h)F(s,s+l)dl/h.

Integration of PWT5 gives

    integral_0^infinity exp(-l/h)L_tilt(s,s+l)dl
                                      =F_base(s)-F_exp(s),      (PWT8)
    F_base(s)=F(s,s).

F_base includes the fixed positive spatial base blur and rational
velocity observation. Only after its ordered removal may it be
identified with the exact-base input entropy in PWT7.

For a finite lag horizon there is its explicit endpoint term instead.
PWT8 returns the full observation entropy loss with coefficient ONE.
It is not, by itself, a lower-ellipticity gain. Any claimed strictness
must identify additional communication from the ACTUAL evolving
physical prior, including transport and current-velocity variation.

## Limits and next action

PWT1--2 are exact for arbitrary common observations. PWT3--6 are
finite-clock identities at positive smoothing under the stated
differentiation/integrability conditions. Infinite clock removal
must retain the exact limits and signed summability; it is not
proved by merely writing the finite-clock formula.

Next executable task: estimate the actual time-integrated difference
between terminal tilted heat loss and current-v heat loss in PWT6,
using physical transport and source dynamics. A comparison on a
frozen arbitrary prior is insufficient, and PWT8 shows why an
unmodified exponential average does not change the critical factor.
