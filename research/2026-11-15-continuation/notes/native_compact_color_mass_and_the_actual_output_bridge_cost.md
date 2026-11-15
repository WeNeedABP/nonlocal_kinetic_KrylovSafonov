# Native compact color mass and the actual output-bridge cost

Date: 2026-11-15 UTC. Author: /root. Abbreviation: **NCM**, version 1.
Status: exact continuation check and a positive compact-mass lemma;
independent review requested. This strengthens the scope of the COF/GDF
obstructions, not a solution or counterexample to the target.

## 1. Which original law is being used

The actual first-product population in IRA/JBP is

    M_t=int_a^min(t,b) m_(s,i)(dx)r_0(v)dv
                                      P^orig_(s,t) ds,

with the immutable color included. Its descendants are NOT killed at
the later gray or box exit. This is verified directly from the exact
native sources:

- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`,
  `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`:
  the introductory source construction retains every later jump, uses
  only a predictable gate at the FIRST birth, and imposes no condition
  on later survival. The paragraph preceding NLA9 explicitly states
  that its bound is on the complete unstopped natural law.
- GSM v2, `56bc611c05c4d75045a0b37a1f0ff2e354fced1a`,
  `../../2026-11-13-continuation/notes/gray_band_exit_and_all_mark_smooth_baseline.md`:
  Section 3 continues the process globally after the stopping time and
  pays the resulting bounded-field errors; Section 4 constructs the
  full original interlaced law at each classical stage.
- JBP v1, `8435117a14ed78899841d99957ccb64c3d01d5e1`, and IRA v1,
  `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`, retain that same population.

Thus the inherited phrase about retaining true exit conventions does
not authorize replacing these descendants by a survival-conditioned
or killed population. The distinction matters for compact mass.

The source input used below is exactly the fixed compact sender and
positive per-color source mass on the common birth strip stated in
NLA's introduction. After the prescribed O(alpha) gray and o_j box
losses, it supplies structural R_x,m_*>0 with

    int_a^b m_(s,i)(B_(R_x))ds>=m_*,       i=0,1.      (NCM1)

Only this integrated form is needed. The stronger pointwise-in-s
per-color source condition is also recorded in DCA Section 1,
`e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646`, but no uncolored total
mass is substituted for NCM1. The native construction of NCM1 remains
the pinned inherited input; the propagation below is proved here.

## 2. Full-row maximal control without first moments

Consider one original continuation from deterministic (s,x,v), up to
a bounded horizon H, at a fixed classical stage. Its velocity jumps
have predictable density q_r(w)|w|^(-d-sigma), with 0<=q<=Lambda and
q_r(w)=q_r(-w). There is no additional continuous velocity martingale
or velocity drift in the original equation. For every R>0,

    P_(s,x,v)(sup_(s<=r<=H)|V_r-v|>R)
                      <=C_(d,sigma) Lambda(H-s) R^-sigma. (NCM2)

Here and below increasing C to cover a right side above one is harmless.
To prove NCM2 split actual marks at R/2. The expected number of marks
larger than R/2 is at most C Lambda(H-s)R^-sigma, so their occurrence
has that probability bound. The remaining compensated martingale has

    E[M]_(H)<=C Lambda(H-s) R^(2-sigma).

The drift correction for changing the truncation radius is zero by
increment evenness; the annulus involved has a finite first integral
at every positive R. The L2 maximal inequality then bounds the chance
that this martingale exceeds R by the same order. On the event with
no large mark it is exactly V-v. This proves NCM2 for EVERY
0<sigma<2 without an unweighted first moment and without deleting
large marks from the original law.

The same estimate holds conditional on a literal birth and its initial
receiver, because all later marks still have the original predictable
upper bound. No independence of their future increments from v or x
is asserted.

## 3. Uniform compact mass of each original color after birth

Choose R_v so that c_v=int_(|v|<=R_v)r_0(v)dv>0. The compact subfamily
of literal births in NCM1 with |v|<=R_v has mass at least c_v m_* for
each color. Choose one structural R large enough that the right side
of NCM2 is at most 1/2 uniformly over the birth strip.

On the retained actual event,

    |V_r|<=R_v+R=:R_V,
    |X_r|<=R_x+(H-a)R_V=:R_X,
                        s<=r<=H,

because X_r=X_s+int_s^r V_u du. Thus for EVERY b<=t<=H,

    M_t({|X|<=R_X, |V|<=R_V, I=i})>=c_v m_*/2,
                                                    i=0,1. (NCM3)

The estimate is made inside the full original measure. All other birth
fibers and all escaping trajectories remain in M_t; only a positive
submeasure was retained to prove a lower bound.

For the original positive Student endpoint ground,

    int_(|X|<=R_X,|V|<=R_V,I=i) g(V)dM_t
        >=[inf_(|v|<=R_V)g(v)] c_v m_*/2=:m_g>0.      (NCM4)

No conservation of weighted mass is needed. The full law conserves
the selected color's ordinary mass; the compact event and the explicit
ground minimum give the weighted lower bound. All constants are
uniform over the native classical index and sufficiently small alpha
after NCM1 has been fixed in its prescribed order.

## 4. Consequences for the exact alternative observations

For GDF v2, `86b5c556d370932b7488682f22785520e8e3bf57`, NCM4 is
precisely its compact-phase premise GDF7 for the SAME actual M_t.
Choose a positive-length compact physical interval J after b and
inside the allowed horizon strip. Choose delta>0 small enough that
J+tau remains inside that strip for 0<tau<=delta. Its actual fine
cost therefore satisfies GDF10, with constants independent of the
native index and fine prefix:

    int_(tau_f)^delta d tau/tau int_T R_GDF(T,tau)dT
            >=c log[(1+log(1/tau_f))/(1+log(1/delta))]. (NCM5)

For COF v1, `5532ff28a3cc34892bb816c4f4af2ebf6cfdeb43`, push the
SAME endpoint-grounded parent forward by S=X+tau V. NCM4 puts both
colors in the fixed compact ball |S|<=R_X+delta R_V with masses at
least m_g. This is exactly COF's compact-color premise. Its common
spatial-output bridge has the same logarithmic-prefix lower cost.
If a Gaussian floor is retained, either use the conditional lower
kernel bound after restricting |Z|<=1, or include that event in the
auxiliary pushforward. Its fixed positive probability is explicitly
absorbed into m_g; no original population is changed.

These two alternative observations therefore fail the old constant
fine-budget interface for the actual native family, under its already
established compact per-color source input. This is stronger than a
frozen-prior calibration. It does not invalidate KCO's DIFFERENT
velocity bridge, whose actual moment proof remains valid, and it does
not prove or refute the original classical Holder target.

## 5. Next mathematical obligation

The original fixed-terminal or coevolving-velocity experiment still
requires the signed terminal-dilation estimate CVP5. Eliminating that
term by the full GDF coevolution incurs the actual cost NCM5. A useful
new observation must be tested against this native compact-mass
mechanism before reusing the constant fine budget.
