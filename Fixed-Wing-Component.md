## ADM_AirplaneInput

## ADM_EngineComponent

**EngIndex**  
_Unique engine identifier. Must not be the same as other engines on the same aircraft._

**vThrustInfo**  
_Amount of force measured in Newtons.  _
_[Newton (unit)](https://en.wikipedia.org/wiki/Newton_(unit))_

**fMaxThrust**  
_Maximum amount of force measured in Newtons._

**fMinThrottle**  
_Min amount of force measured as 'Percent of MaxThrust'._

**fMinRPM**  
_Minimum engine RPM. Used for sound and animations._

**fMaxRPM**  
_Maximum engine RPM. Used for sound and animations._

## ADM_FixedWingSimulation

**Wings**  
*ADM_Wing*  
_Collection of 2D sections that create a 3D wing._

- **vRootPosition**  
  _Location for the beginning of the wing in local coordinates._

- **Sections**  
  *ADM_WingSections*

  - **Span**  
    _The length of the section measured in the +X local direction (measured in 'Meters')._

  - **Chord**  
    _The width of the section measured in 'Meters'._

  - **AC Position**  
    _The position for the aerodynamic center for this section measured in 'Percent Chord'.  _
    _[Chord (aeronautics)](https://en.wikipedia.org/wiki/Chord_(aeronautics))_

  - **TwistAngle**  
    _Amount of rotation around the +X local direction measured in 'Degrees'._

  - **SweepAngle**  
    _Amount of rotation around the +Y local direction measured in 'Degrees'._

  - **DihedralAngle**  
    _Amount of rotation around the +Z local direction measured in 'Degrees'._

  - **vLiftCurve**  
    _Coefficient of Lift [non-dimensional] vs Angle of Attack [Degrees].  _
    _Negative 90 to positive 90 degrees._

  - **vDragCurve**  
    _Coefficient of Drag [non-dimensional] vs Angle of Attack [Degrees].  _
    _Negative 90 to positive 90 degrees._

  - **ControlSurfaces**  
    *ADM_ControlSurface*

    - **Type Flap**
      - **Types**
        _- None_
        _- Aeleron_
        _- Elevator_
        _- Rudder_
        _- Speedbrake_
        _- Flap_

    - **bAutoZero**  
      _If Auto Zero is 'True', the control surface will return to 'Zero Angle' when input is released._

    - **fChordPercent**  
      _The width of the control surface measured in 'Percent Chord'._

    - **fMaxAngle**  
      _Maximum rotation angle measured in 'Degrees'._

    - **fMinAngle**  
      _Minimum rotation angle measured in 'Degrees'._

    - **fMaxActuationRate**  
      _How quickly the control surface rotates measured in 'Degrees per Second'._

    - **sSignal**  
      _Name of the signal for animation._

    - **vDragCurve**  
      _How much the Coefficient of Drag vs Angle of Attack changes for the section when the control surface is fully deployed._

    - **vLiftCurve**  
      _How much the Coefficient of Lift vs Angle of Attack changes for the section when the control surface is fully deployed._

- **Aerodynamic Center Offset**  
  _Offset in local space measured in 'Meters'._

- **Frontal Drag Area**  
  _Projected fuselage surface area onto the x-y local plane measured in 'Meters Sq'._

- **Frontal Drag Coefficient**  
  _Coefficient of drag [non-dimensional]._

- **Side Drag Area**  
  _Projected fuselage surface area onto the z-y local plane measured in 'Meters Sq'._

- **Side Drag Coefficient**  
  _Coefficient of drag [non-dimensional]._

- **Wind Strength**  
  _Artificially scaling how much wind affects the aircraft. Measured in 'Percent'._

## Gear  
***ADM_LandingGear***

- ****Drag Area****  
  _Projected gear surface area onto the x-y local plane measured in 'Meters Sq'._

- ****Drag Coefficient****  
  _Projected gear surface area onto the z-y local plane measured in 'Meters Sq'._

- ****Signal****  
  Signal for gear animation.

- ****Position****  
  Position of gear in local space.

- ****Rotation Angle****  
  Maximum rotation angle for gear.

- ****Rotation Rate****  
  How quickly the gear rotates measured in 'Degrees per Second'.

