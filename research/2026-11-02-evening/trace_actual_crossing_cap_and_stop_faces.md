# Actual crossing caps, original-profile fidelity, and the missing face allocation

Date: 2 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary candidate; independent audit requested.
The first part removes PCP's velocity exit in WCP's full-tail scope
1<sigma<2. The second part records the exact physical stopping faces
and why they do not determine a capped pressure lift by themselves.

## ACS1. Use the actual WCP crossing measure

Work in one physical dimension and fix a buffered strip [s,T]. Use two
independent particles of the SAME original sharp construction. Their
initial labels I,I' remain immutable and their ORIGINAL martingales are
M=U(t,X,V), M'=U(t,X',V'). Write D=X-X' and W=V-V'.

Assume WCP1: the full original velocity row is increment-even with the
stable upper bound and retained lower floor, no continuous velocity
martingale or symmetric-truncation drift, bounded initial phase support,
and 1<sigma<2. Choose any p with 1<p<sigma. The actual velocities are
true H^p martingales, and the buffered spatial marginals are nonatomic.
These are WCP's already established full-tail hypotheses; no new scope
extension of WCP is claimed here.

WCP3--5 identify the critical pressure with actual transverse meetings:

    A_t=sum_(s<tau<=t: D_tau=0, W_tau!=0) |W_tau|,
    Lambda(phi)=(1/2)E integral phi(t,X_t,V_t,I,V'_t,I') dA_t.
                                                            (ACS1.1)

Here the pressure is kept marked by its actual two particles. WCP's
proof also applies with any bounded initial pair tag, in particular
1_(I!=I'). We may therefore use the opposite-color clock

    A_t^opp=1_(I!=I') A_t.                           (ACS1.2)

Every meeting in this strip is a time at which neither velocity jumps,
almost surely. The proof is WCP's annular compensation against
P(X_t=X'_t)=0, followed by exhaustion of annuli. Consequently U and both
M values are continuous at each transverse meeting. No arbitrary phase
representative or source receiving trace is being substituted there.

The nonnegative crossing sums are finite almost surely and define an
adapted increasing cadlag clock. Transverse meetings are isolated at
every fixed positive velocity-gap cutoff; their weights can then be
exhausted monotonically. Adaptedness follows because each meeting and
its weight are read from the phase paths up to that time.

## ACS2. The moment bound needed for a retained cap

For Gaussian g_epsilon set

    A_epsilon=integral_s^T g_epsilon(D_t)W_t^2 dt.

WCP7 gives sup_epsilon E A_epsilon^p<=C_p. Its transverse cutoff proof,
together with the BPT small-gap bound, actually gives

                         A_epsilon -> A_T in L1.   (ACS2.1)

For clarity, at each fixed gap cutoff the tube converges pathwise to the
finite weighted sum and WCP7 gives uniform integrability, hence L1
convergence. The omitted low-gap tube has expectation O(delta^(2-p0))
uniformly in epsilon. Fatou gives the same bound for the omitted crossing
sum. First remove epsilon and then delta. This proves ACS2.1.

Take an almost surely convergent subsequence and apply Fatou to the pth
power. Thus

    E A_T^p<=C_p,
    E(A_T-K)_+<=C_p K^(1-p),             K>0.       (ACS2.2)

The same statements hold for A^opp. Constants are uniform over a sharp
family with fixed T and fixed bounded initial support. No velocity exit
or moment of order two has been inserted.

## ACS3. A cap of the actual crossing clock has a linear error

Choose either A or A^opp and put C_t=min{A_t,K}. The clock is generally
DISCONTINUOUS: its atoms are actual meetings. The last retained atom may
be partial. Explicitly, at a meeting tau,

    Delta C_tau=min{|W_tau|,(K-A_(tau-))_+}

when the selected initial pair tag is one; after the cap it is zero.
Define Lambda^K by replacing dA with dC in ACS1.1. Then

    0<=Lambda^K<=Lambda,
    ||Lambda-Lambda^K||=(1/2)E(A_T-K)_+
                                  <=(C_p/2)K^(1-p).          (ACS3.1)

Both clocks are evaluated on the actual pair filtration. The jump-clock
form of SCT, or inverse-level sampling directly, gives

    integral [|U(t,x,v)-i|+|U(t,x,v')-i'|]dLambda^K
       <=(K/2)[E|M_T-I|+E|M'_T-I'|].              (ACS3.2)

To check the chronology, for almost every u in (0,K), let tau_u be the
first time C reaches u. It is a genuine stopping time. Its contribution
exists only on {u<=C_T}; this event is known at tau_u. Conditional Jensen
and optional sampling yield

    E[1_(u<=C_T)|M_(tau_u)-I|]
       <=E[1_(u<=C_T)|M_T-I|].

Integrate over u, and repeat for M'. The jump contribution is the
POSTtime value, exactly the current phase at the meeting. Continuity of
the phase there additionally makes the pre/post distinction harmless;
it is not used to replace optional sampling with an ordinary-time law.

The sharp construction supplies E|M_T-I|<=C_T alpha by its separate
clipped-error and overshoot estimates. Thus ACS3.2 is O(K alpha).
It is not inferred from the squared prediction error alone.

If an uncapped opposite-color pressure has a uniform mass m_*>0,
choose a fixed K with (C_p/2)K^(1-p)<=m_*/2. The capped actual crossing
pressure retains at least m_*/2 mass and has the displayed O(alpha)
fidelity. This is a direct statement about actual crossing times; no
spatial observation limit is needed to define the capped measure.

The old spatial CDF F is continuous on the buffered strip. Pushing by
(t,x)->(t,F_t(x)) gives a positive capped submeasure of the canonical
quantile pressure Pi of WCP4, with the same mass loss and the same marked
profile error. This is only a positive measure statement. It does not
supply a normal current on the quantile or Minty chart.

## ACS4. Genuine stopping does supply the physical endpoint balance

For either a prelimit continuous pressure clock or the actual crossing
clock, let theta be its cap-hitting time, truncated at T. It may also be
truncated by a genuine velocity exit. Each is a pair stopping time.
For the first particle, any smooth compactly supported kinetic test phi satisfies

    E phi(theta,X_theta,V_theta)-E phi(s,X_s,V_s)
       =E integral_s^theta
           (partial_t+v partial_x+L_k)phi(t,X_t,V_t)dt.        (ACS4.1)

The original full generator is unchanged, and the actual POSTstop state
appears at the endpoint. The same formula holds for the second particle
and after multiplying by any initial pair tag. Disintegrating the
surviving occupation gives its genuine killed forward equation with
the stopping endpoint measure. This is not conditioning a process to
survive and calling the resulting normalized law a martingale law.

Optional sampling also gives

    E|U(theta,X_theta,V_theta)-I|<=E|M_T-I|.         (ACS4.2)

Thus the actual cap face, and a genuine velocity-exit face if present,
have their original-profile fidelity payment. The first formula is a
weak physical phase balance. Additional moments or the applicable bounded
hinge construction are still required before calling a threshold lift a
normal current; ACS4.1 does not assert an arbitrary nonlocal velocity
distribution is a finite measure.

## ACS5. Two distinct obstructions survive the physical stopping balance

### A. The Hessian introduces a fresh partner

The physical stopped first-particle occupation contains the history tag
1_(t<theta), where theta depended on its originally chosen partner. Its
push through the OLD Minty potential is multiplied by the old Hessian.
That Hessian is computed from the whole old spatial posterior, hence
introduces a FRESH partner in the pair formula. The resulting pair
weight is the first particle's projected survival tag paired with this
fresh old posterior. It is not the originally capped pair weight.

Therefore the bound C_T<=K for the original pair clock does not bound
the Hessian pressure of the stopped marginal current. Integrating the
partner out before making a cap can fix this mismatch for the quadratic
pressure clock, but the full EMD vector still contains its tag-difference
term proportional to |W| rather than W^2. That inverse-gap mass has not
been paid by ACS3.

### B. A limiting physical stop face does not record the last pressure fraction

There is also a precise boundary-allocation issue. Near one transverse
meeting tau, suppose D_tau=0, W_tau=w!=0 and W is continuous. A spatial
tube of width epsilon accumulates pressure |w| across this meeting.
Stopping that CONTINUOUS tube clock at any prescribed fraction
theta0|w|, 0<theta0<1, produces stopping times tending to the SAME tau.
All ordinary stopped occupation measures and their phase endpoints
have the same limit as theta0 varies. The retained pressure atom,
however, is theta0|w| and depends on theta0.

The calculation is already exact for D_t=t, W_t=1 on [-1,1]. If g is a
positive centered Gaussian density and G its CDF, then

    A_epsilon(t)=G(t/epsilon)-G(-1/epsilon).

The stop at level theta0 satisfies t_epsilon->0, while the retained
pressure is exactly theta0 for all sufficiently small epsilon. The
limiting time occupation is 1_(t<0)dt and its limiting endpoint is at
time zero for every theta0. The same local asymptotic follows from
D_(tau+r)=w r+o(r), W_(tau+r)->w at any actual transverse meeting.

This is a geometric face calculation, not a counterexample to the
stable-row problem. It shows that the limiting stopped physical current
and its ordinary endpoint cannot, by themselves, determine which
fraction of a pressure atom the prelimit cap retained. A claimed chart
identity must carry that extra pressure-face allocation or prove an
appropriate compensated cancellation. Simply saying that the cap is a
stopping time does not make this nonlinear limit commute.

ACS3 therefore gives a usable canonical chronological pressure submeasure
with linear original-U error and explicit retained mass. ACS4 gives its
associated genuine stopping faces. Neither removes the fresh-partner,
inverse-gap, or final pressure-atom allocation gates in ACS5.

Dependencies: WCP1--7 and its BPT low-gap estimate; SCT's inverse-level
optional sampling; PCP2's original MRP L1 error premise. All additional
cap, moment and face calculations are supplied above.
